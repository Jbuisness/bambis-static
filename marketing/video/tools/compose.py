#!/usr/bin/env python3
"""Compose a 9:16 (1080x1920) Bambi's ad from a JSON spec.

Layout: solid brand background, headline in the safe zone (y 270-580, out of the top 250 px),
square product media (1080x1080) at y=600, end card with the real box photo.
Media can be a Veo clip (any aspect, square-cropped at `cx`) or a REAL photo (slow push/pan, no AI).
Captions are rendered with Pillow (brand fonts) and composited by ffmpeg, so no text is ever AI-generated.

usage: compose.py spec.json   (needs Pillow; run with the scratch venv)
spec: {"out": "out/ads/B04-a.mp4", "theme": "green"|"cream", "shots": [
         {"src": "out/veo/x.mp4", "ss": 1.0, "dur": 2.0, "cx": 0.5, "text": "100 PIECES."},
         {"src": "refs/fork-01-three-forks.jpg", "dur": 2.0, "move": "in", "text": "50 FORKS."}],
       "end": {"src": "refs/box-02-closed-with-set-marble.jpg", "title": "Bambi's", "line": "100% bamboo cutlery", "dur": 2.5}}
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, '..', '..', 'site', 'assets', 'fonts')
HEAD = os.path.join(FONTS, 'archivoblack_n4-f60f1927c27470e666802dedb7cb371f393082b1.woff')
BODY = os.path.join(FONTS, 'dmsans_n7-af5c214f5116410ca1d53a2090665620e78e2e1b.woff')
THEMES = {'green': ('#234B35', '#FBF7F0', '#C8E64A'), 'cream': ('#FBF7F0', '#234B35', '#234B35')}
W, H, M, MY, FPS = 1080, 1920, 1080, 600, 30


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def wrap(draw, text, font, width):
    lines, line = [], ''
    for word in text.split():
        test = (line + ' ' + word).strip()
        if draw.textlength(test, font=font) <= width or not line:
            line = test
        else:
            lines.append(line); line = word
    lines.append(line)
    return lines


def card(text, theme, path, sub=None, logo=False):
    bg, fg, accent = THEMES[theme]
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    size = 118
    while True:
        font = ImageFont.truetype(HEAD, size)
        lines = [l for part in text.split('\n') for l in wrap(d, part, font, W - 140)]
        lh = int(size * 1.12)
        if len(lines) * lh <= 300 or size <= 52:
            break
        size -= 6
    y = 270 + (310 - len(lines) * lh) // 2
    for ln in lines:
        d.text(((W - d.textlength(ln, font=font)) / 2, y), ln, font=font, fill=fg); y += lh
    small = ImageFont.truetype(BODY, 34)
    mark = "Bambi's"
    d.text(((W - d.textlength(mark, font=small)) / 2, 180), mark, font=small, fill=accent)
    if sub:
        f2 = ImageFont.truetype(BODY, 44)
        y2 = MY + M + 60
        for ln in wrap(d, sub, f2, W - 160):
            d.text(((W - d.textlength(ln, font=f2)) / 2, y2), ln, font=f2, fill=fg); y2 += 58
    im.save(path)


def media(shot, path, tmp):
    src = os.path.join(ROOT, shot['src']) if not os.path.isabs(shot['src']) else shot['src']
    dur = shot['dur']; n = int(dur * FPS)
    if src.lower().endswith(('.mp4', '.mov')):
        cx = shot.get('cx', 0.5)
        vf = (f"crop='min(iw,ih)':'min(iw,ih)':'(iw-min(iw,ih))*{cx}':'(ih-min(iw,ih))*{shot.get('cy', 0.5)}',"
              f"scale={M}:{M}:flags=lanczos,fps={FPS},setsar=1")
        run(['ffmpeg', '-y', '-ss', str(shot.get('ss', 0)), '-t', str(dur), '-i', src, '-an', '-vf', vf,
             '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', path])
    else:
        z = shot.get('zoom', 1.10); mv = shot.get('move', 'in')
        zexpr = f"1+({z}-1)*on/{n}" if mv != 'out' else f"{z}-({z}-1)*on/{n}"
        if mv in ('in', 'out'): x, y = 'iw/2-(iw/zoom/2)', 'ih/2-(ih/zoom/2)'
        elif mv == 'l': zexpr, x, y = str(z), f'(iw-iw/zoom)*(1-on/{n})', 'ih/2-(ih/zoom/2)'
        elif mv == 'r': zexpr, x, y = str(z), f'(iw-iw/zoom)*(on/{n})', 'ih/2-(ih/zoom/2)'
        else: zexpr, x, y = str(z), 'iw/2-(iw/zoom/2)', f'(ih-ih/zoom)*(on/{n})'
        vf = (f"scale={M*4}:{M*4}:force_original_aspect_ratio=increase,crop={M*4}:{M*4},"
              f"zoompan=z='{zexpr}':x='{x}':y='{y}':d={n}:s={M}x{M}:fps={FPS},setsar=1")
        run(['ffmpeg', '-y', '-loop', '1', '-i', src, '-vf', vf, '-frames:v', str(n),
             '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', path])


def segment(shot, theme, i, tmp, sub=None):
    bgp = os.path.join(tmp, f'bg{i}.png'); mp = os.path.join(tmp, f'm{i}.mp4'); out = os.path.join(tmp, f's{i}.mp4')
    card(shot.get('text', ''), theme, bgp, sub=sub)
    media(shot, mp, tmp)
    r = 36  # rounded corners via alpha mask
    mask = os.path.join(tmp, f'mask.png')
    if not os.path.exists(mask):
        mk = Image.new('L', (M - 80, M - 80), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, M - 81, M - 81), r, fill=255); mk.save(mask)
    fc = (f"[1:v]scale={M-80}:{M-80}[v];[2:v]format=gray[a];[v][a]alphamerge[va];"
          f"[0:v][va]overlay=40:{MY}:shortest=1,format=yuv420p[o]")
    run(['ffmpeg', '-y', '-loop', '1', '-i', bgp, '-i', mp, '-loop', '1', '-i', mask, '-filter_complex', fc,
         '-map', '[o]', '-t', str(shot['dur']), '-r', str(FPS), '-c:v', 'libx264', '-crf', '19', '-preset', 'medium',
         '-pix_fmt', 'yuv420p', out])
    return out


def main(spec_path):
    spec = json.load(open(spec_path)); theme = spec.get('theme', 'green')
    with tempfile.TemporaryDirectory() as tmp:
        segs = [segment(s, theme, i, tmp) for i, s in enumerate(spec['shots'])]
        end = spec.get('end')
        if end:
            e = {'src': end['src'], 'dur': end.get('dur', 2.5), 'move': 'in', 'zoom': 1.06, 'text': end.get('title', "Bambi's")}
            segs.append(segment(e, theme, 99, tmp, sub=(end.get('line', '') + '  ·  bambis.store').strip(' ·')))
        lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
        out = os.path.join(ROOT, spec['out']); os.makedirs(os.path.dirname(out), exist_ok=True)
        run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
             '-shortest', '-c:v', 'libx264', '-crf', '21', '-preset', 'slow', '-pix_fmt', 'yuv420p',
             '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', out])
        print(out, os.path.getsize(out))


if __name__ == '__main__':
    for p in sys.argv[1:]:
        main(p)
