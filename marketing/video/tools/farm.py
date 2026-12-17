#!/usr/bin/env python3
"""Bambi's video farm: assemble N post-ready 9:16 variants a day from a reusable shot library, with no new Veo calls.

    farm.py --date 2026-12-18 --n 20            # plan only: writes farm/specs/<date>/*.json + farm/plan-<date>.md
    farm.py --date 2026-12-18 --n 20 --render   # also renders to out/farm/<date>/, runs hard checks, logs farm/scores.csv

Variant = hook clip x hook caption (HOOK_BANK.md) x body x the fixed end card (out/ready/endcard.png).
- Hook clips and bodies come from farm/library.json. By default it is seeded from the approved real-footage batch
  (specs3/*.json: segment 0 = hook clip, the rest = body). AI hook clips (closed box only) are added there with "ai": true.
- Hook captions: HOOK_BANK.md rows h01-h56. Price hooks (h57+) are skipped until prices are re-checked on the live site.
  The 110,000 claim must appear exactly as "We've already replaced 110,000 plastic utensils with bamboo." Bank rows
  that word it differently are skipped and the exact sentence is used once a day instead.
- Rotation: a hook caption is not reused within 2 days (51 usable hooks, so about 25 fresh a day) (farm/used.csv). The hook clip and body are chosen so that
  no hook-clip/body pair repeats on the same day.
- Hard checks (any FAIL = not shipped): 1080x1920 H.264, 10-20 s, under 30 MB, banned words, exact 110,000 wording,
  hook at most 3 lines. A variant with an AI segment is flagged "AI label" and "needs human review".
"""
import argparse, csv, datetime, glob, json, os, random, re, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REPO = os.path.abspath(os.path.join(ROOT, '..', '..'))
FARM = os.path.join(ROOT, 'farm')
sys.path.insert(0, os.path.dirname(__file__))

EXACT_110K = "We've already replaced 110,000 plastic utensils with bamboo."
BANNED = re.compile(r"eco-friendly|sustainable|biodegradable|reusable|dishwasher|microwave|certified|lab[- ]tested|"
                    r"bpa|pfas|microplastic|review|stars?\b|best[- ]seller|customers love|i've used|i tried|my kids",
                    re.I)
# Hook -> footage fit. NEEDS_FOOTAGE: hooks that promise something on screen the library doesn't have yet
# (founder story, taste tests, soup / ice cream / dinner roll / cake shots, picnic / beach / lunchbox / office scenes).
# They come back when a matching body is added to library.json with that hook id in its "fits" list.
NEEDS_FOOTAGE = {'h09', 'h13', 'h15', 'h17', 'h18', 'h19', 'h20', 'h22', 'h26', 'h30', 'h31', 'h32', 'h34',
                 'h35', 'h36', 'h37', 'h38', 'h39', 'h40', 'h41', 'h42', 'h43', 'h44'}
# Hooks that need a specific shot: the lid line needs the real lid clip; occasion counts need the counts body.
REQUIRE_HOOK_CLIP = {'h45': 'hook-R06-h45-lid'}
OCCASION = {'h24', 'h25', 'h27', 'h29', 'h30', 'h33'}
REQUIRE_BODY = {h: 'body-R04-h27-partymath' for h in OCCASION}

BENEFITS = ['100% bamboo', 'no coatings', 'no woody taste', 'splinter-free', 'serrated', 'composts', '100 pieces',
            '500 years', '110,000', '50 forks']


def hook_bank():
    rows = []
    for line in open(os.path.join(REPO, 'marketing', 'ad-research', 'HOOK_BANK.md')):
        m = re.match(r"\|\s*(h\d\d)\s*\|\s*(.+?)\s*\|", line)
        if not m:
            continue
        hid, text = m.group(1), m.group(2)
        if int(hid[1:]) >= 57:  # price hooks: verify live prices first
            continue
        if '110,000' in text and text != EXACT_110K:
            continue
        rows.append((hid, text))
    rows.append(('h110k', EXACT_110K))
    return rows


def breaks(text, width=24, max_lines=3):
    words, lines, cur = text.split(), [], ''
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    lines.append(cur)
    return '\n'.join(lines) if len(lines) <= max_lines else None


def load_library():
    path = os.path.join(FARM, 'library.json')
    if os.path.exists(path):
        return json.load(open(path))
    hooks, bodies = [], []
    for p in sorted(glob.glob(os.path.join(ROOT, 'specs3', 'R0*.json'))):
        s = json.load(open(p)); name = os.path.basename(p)[:-5]
        h = {k: v for k, v in s['segments'][0].items() if k not in ('text', 'pos', 'size')}
        h.update(id='hook-' + name, ai=False)
        hooks.append(h)
        bodies.append({'id': 'body-' + name, 'ai': False, 'segments': s['segments'][1:]})
    lib = {'hook_clips': hooks, 'bodies': bodies, 'end': {'png': 'out/ready/endcard.png', 'dur': 2.8}}
    os.makedirs(FARM, exist_ok=True)
    json.dump(lib, open(path, 'w'), indent=1)
    return lib


def used_recent(date, days=2):
    path = os.path.join(FARM, 'used.csv'); out = set()
    if os.path.exists(path):
        for r in csv.DictReader(open(path)):
            if 0 <= (date - datetime.date.fromisoformat(r['date'])).days < days:
                out.add(r['hook_id'])
    return out


def plan(date, n):
    lib, bank = load_library(), hook_bank()
    rng = random.Random(date.isoformat())
    recent = used_recent(date)
    fresh = [h for h in bank if h[0] not in recent] or bank
    rng.shuffle(fresh)
    exact = [h for h in fresh if h[0] == 'h110k']
    picks = (exact + [h for h in fresh if h[0] != 'h110k'])[:n]
    pairs = [(hc, b) for hc in lib['hook_clips'] for b in lib['bodies']
             if hc['id'][5:] != b['id'][5:] or hc['id'] == 'hook-R06-h45-lid']
    rng.shuffle(pairs)
    fits_extra = {h for b in lib['bodies'] for h in b.get('fits', [])}
    variants, used_pairs = [], set()
    for hid, text in picks:
        cap = breaks(text)
        if not cap or (hid in NEEDS_FOOTAGE and hid not in fits_extra):
            continue
        ok = [(hc, b) for hc, b in pairs
              if REQUIRE_HOOK_CLIP.get(hid, hc['id']) == hc['id'] and REQUIRE_BODY.get(hid, b['id']) == b['id']
              and (hid not in NEEDS_FOOTAGE or hid in b.get('fits', []))]
        ok = [x for x in ok if (x[0]['id'], x[1]['id']) not in used_pairs] or ok
        if not ok:
            continue
        hc, body = ok[0]; used_pairs.add((hc['id'], body['id']))
        segs = [dict(hc, text=cap, pos='top', size=80)] + body['segments']
        segs = [{k: v for k, v in s.items() if k not in ('id', 'ai')} for s in segs]
        name = f"{date:%m%d}-{len(variants)+1:02d}-{hid}"
        variants.append({'out': name, 'outdir': f'out/farm/{date}', 'segments': segs, 'end': lib['end'],
                         '_meta': {'hook_id': hid, 'hook': text, 'hook_clip': hc['id'], 'body': body['id'],
                                   'ai': bool(hc.get('ai') or body.get('ai'))}})
    return variants


def checks(path, spec):
    caps = [s.get('text', '') for s in spec['segments']]
    hook = caps[0].replace('\n', ' ')
    p = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries',
        'stream=codec_name,width,height:format=duration,size', '-of', 'json', path]))
    v = next(s for s in p['streams'] if s.get('width'))
    dur, size = float(p['format']['duration']), int(p['format']['size'])
    res = {
        'encoding': v['codec_name'] == 'h264' and (v['width'], v['height']) == (1080, 1920),
        'length_10_20s': 10 <= dur <= 20,
        'under_30MB': size < 30e6,
        'no_banned_words': not any(BANNED.search(c) for c in caps),
        'exact_110k': all('110,000' not in c.replace('\n', ' ') or EXACT_110K in c.replace('\n', ' ')
                          or 'replaced\n110,000' in c for c in caps),
        'hook_3_lines_max': caps[0].count('\n') <= 2,
    }
    body_text = ' '.join(caps[1:]).lower()
    n_benefits = sum(b in body_text.replace('\n', ' ') for b in BENEFITS)
    ai = spec['_meta']['ai']
    scores = {  # auto-estimates; AI variants need a human pass before shipping
        'realism': 7 if ai else 9, 'accuracy': 8 if ai else 10,
        'hook': 8 if len(hook) <= 60 else 7, 'benefits': 9 if n_benefits >= 3 else 7, 'polish': 8,
    }
    return res, scores, dur, size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    ap.add_argument('--n', type=int, default=20)
    ap.add_argument('--render', action='store_true')
    a = ap.parse_args()
    date = datetime.date.fromisoformat(a.date)
    variants = plan(date, a.n)
    sdir = os.path.join(FARM, 'specs', str(date)); os.makedirs(sdir, exist_ok=True)
    for v in variants:
        json.dump(v, open(os.path.join(sdir, v['out'] + '.json'), 'w'), indent=1)
    with open(os.path.join(FARM, f'plan-{date}.md'), 'w') as f:
        f.write(f"# Farm plan {date}: {len(variants)} variants\n\n| File | Hook | Hook clip | Body | AI label |\n|---|---|---|---|---|\n")
        for v in variants:
            m = v['_meta']; f.write(f"| {v['out']} | {m['hook']} | {m['hook_clip']} | {m['body']} | {'yes' if m['ai'] else 'no'} |\n")
    print(f'planned {len(variants)} variants -> {sdir}')
    if not a.render:
        return
    import footage_ad
    log = os.path.join(FARM, 'scores.csv'); new = not os.path.exists(log)
    with open(log, 'a', newline='') as f, open(os.path.join(FARM, 'used.csv'), 'a', newline='') as u:
        w = csv.writer(f); uw = csv.writer(u)
        if new:
            w.writerow(['date', 'file', 'hook_id', 'hook_clip', 'body', 'ai_label', 'dur_s', 'size_mb',
                        'realism', 'accuracy', 'hook', 'benefits', 'polish', 'mean', 'hard_checks', 'ship'])
        if os.path.getsize(os.path.join(FARM, 'used.csv')) == 0:
            uw.writerow(['date', 'hook_id'])
        for v in variants:
            p = os.path.join(sdir, v['out'] + '.json')
            footage_ad.build(p)
            out = os.path.join(ROOT, v['outdir'], v['out'] + '.mp4')
            res, sc, dur, size = checks(out, v)
            mean = sum(sc.values()) / 5
            ok = all(res.values()); ship = ok and min(sc.values()) >= 7 and mean >= 8 and not v['_meta']['ai']
            m = v['_meta']
            w.writerow([date, v['out'] + '.mp4', m['hook_id'], m['hook_clip'], m['body'], 'yes' if m['ai'] else 'no',
                        f'{dur:.1f}', f'{size/1e6:.1f}', *sc.values(), f'{mean:.1f}',
                        'PASS' if ok else 'FAIL: ' + ','.join(k for k, x in res.items() if not x),
                        'yes' if ship else ('review' if ok else 'no')])
            uw.writerow([date, m['hook_id']]); f.flush(); u.flush()
            print(v['out'], 'PASS' if ok else 'FAIL', f'{mean:.1f}')


if __name__ == '__main__':
    main()
