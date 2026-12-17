#!/usr/bin/env python3
"""Build a 9:16 1080x1920 ad from real footage (and Veo shots made from real frames),
with captions drawn over the footage.

usage: footage_ad.py spec.json [more.json ...]

Spec:
{
  "out": "B04-a",                      # written to out/ads2/<out>.mp4
  "segments": [
    {"src": "out/real/IMG_5059.mov",   # paths relative to marketing/video
     "ss": 0, "dur": 1.6,
     "grade": true,                    # haze-cutting grade for the backlit phone clips
     "crop": [x, y, w, h],             # optional, fractions of the frame, then scaled to fill
     "zoom": 0.04,                     # optional slow push-in over the segment (fraction)
     "text": "100 PIECES.",            # caption; \n for a line break
     "pos": "mid",                     # top | mid | low
     "size": 92}
  ],
  "end": {"src": "out/real/IMG_5060.mov", "ss": 4.0, "grade": true,
          "title": "Bambi's", "line": "100 pieces of pure bamboo", "dur": 2.5}
}

Captions are rendered with Pillow in the brand font; no text is AI-generated.
The source audio (room sound, cardboard, bamboo taps) is kept on every cut.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
FONTS = os.path.join(ROOT, '..', '..', 'site', 'assets', 'fonts')
HEAD = os.path.join(FONTS, 'archivoblack_n4-f60f1927c27470e666802dedb7cb371f393082b1.woff')
BODY = os.path.join(FONTS, 'dmsans_n7-af5c214f5116410ca1d53a2090665620e78e2e1b.woff')
W, H, FPS = 1080, 1920, 30
GRADE = "curves=all='0/0 0.25/0.12 0.6/0.55 1/0.95',eq=saturation=1.15:contrast=1.08,unsharp=5:5:0.5"
GREEN, CREAM, LIME = (35, 75, 53), (251, 247, 240), (200, 230, 74)
POS = {'top': 300, 'mid': 760, 'low': 1180}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit('ffmpeg failed:\n' + ' '.join(cmd) + '\n' + r.stderr[-2000:])


def has_audio(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries',
                        'stream=index', '-of', 'csv=p=0', path], capture_output=True, text=True)
    return bool(r.stdout.strip())


def wrap(d, text, font, width):
    out = []
    for part in text.split('\n'):
        line = ''
        for w in part.split():
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=font) <= width or not line:
                line = t
            else:
                out.append(line); line = w
        out.append(line)
    return out


def caption_png(text, pos, size, path):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(HEAD, size)
    if '\n' in text:  # explicit line breaks: keep them, shrink the font until every line fits
        lines = text.split('\n')
        while size > 40 and max(d.textlength(l, font=font) for l in lines) > W - 160:
            size -= 2; font = ImageFont.truetype(HEAD, size)
    else:
        lines = wrap(d, text, font, W - 200)
    lh = int(size * 1.22)
    y = POS.get(pos, 760) - (lh * len(lines)) // 2 if pos == 'mid' else POS.get(pos, 300)
    box = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=font)
        x0 = (W - tw) / 2
        yy = y + i * lh
        bd.rounded_rectangle([x0 - 34, yy - 14, x0 + tw + 34, yy + lh - 4], radius=22, fill=(20, 32, 24, 200))
    im = Image.alpha_composite(im, box); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=font)
        d.text(((W - tw) / 2, y + i * lh), ln, font=font, fill=CREAM)
    im.save(path)


def end_png(spec, frame, path):
    bg = Image.open(frame).convert('RGB').resize((W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(14))
    shade = Image.new('RGB', (W, H), GREEN)
    im = Image.blend(bg, shade, 0.72)
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(HEAD, 150); f2 = ImageFont.truetype(BODY, 58); f3 = ImageFont.truetype(HEAD, 64)
    t = spec.get('title', "Bambi's")
    d.text(((W - d.textlength(t, font=f1)) / 2, 640), t, font=f1, fill=CREAM)
    y = 860
    for ln in wrap(d, spec.get('line', ''), f2, W - 200):
        d.text(((W - d.textlength(ln, font=f2)) / 2, y), ln, font=f2, fill=CREAM); y += 74
    url = spec.get('cta', 'bambis.store')
    tw = d.textlength(url, font=f3)
    d.rounded_rectangle([(W - tw) / 2 - 50, y + 60, (W + tw) / 2 + 50, y + 190], radius=65, fill=LIME)
    d.text(((W - tw) / 2, y + 88), url, font=f3, fill=GREEN)
    note = spec.get('note')
    if note:
        f4 = ImageFont.truetype(BODY, 34)
        d.text(((W - d.textlength(note, font=f4)) / 2, 1500), note, font=f4, fill=CREAM)
    im.save(path)


def fit(seg):
    vf = []
    if seg.get('grade'):
        vf.append(GRADE)
    c = seg.get('crop')
    if c:
        vf.append(f"crop=iw*{c[2]}:ih*{c[3]}:iw*{c[0]}:ih*{c[1]}")
    vf.append(f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps={FPS}")
    z = seg.get('zoom')
    if z:
        n = int(seg['dur'] * FPS)
        vf.append(f"scale={W*2}:{H*2}:flags=lanczos,zoompan=z='1+{z}*on/{n}':d=1:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':s={W}x{H}:fps={FPS}")
    return ','.join(vf)


def render_segment(seg, tmp, i):
    src = os.path.join(ROOT, seg['src'])
    out = os.path.join(tmp, f'seg{i:02d}.mp4')
    dur = seg['dur']
    if src.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):  # real still photo: loop it (use zoom for a push-in)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(dur), '-i', src]
    else:
        cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(seg.get('ss', 0)), '-t', str(dur), '-i', src]
    vchain = f"[0:v]{fit(seg)}[v0]"
    if seg.get('text'):
        png = os.path.join(tmp, f'cap{i:02d}.png')
        caption_png(seg['text'], seg.get('pos', 'mid'), seg.get('size', 92), png)
        cmd += ['-loop', '1', '-t', str(dur), '-i', png]
        vchain += ";[v0][1:v]overlay=0:0:shortest=1[v]"
    else:
        vchain += ";[v0]null[v]"
    if has_audio(src):
        achain = f";[0:a:0]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{dur},afade=t=in:d=0.04,afade=t=out:st={max(dur-0.06,0)}:d=0.06[a]"
        cmd += ['-filter_complex', vchain + achain, '-map', '[v]', '-map', '[a]']
    else:
        cmd += ['-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo',
                '-filter_complex', vchain, '-map', '[v]', '-map', f"{2 if seg.get('text') else 1}:a"]
    cmd += ['-t', str(dur), '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
            '-r', str(FPS), '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', out]
    run(cmd)
    return out


def render_end(end, tmp):
    if end.get('png'):  # fixed, pre-rendered end card (e.g. out/ready/endcard.png)
        png = os.path.join(ROOT, end['png'])
    else:
        src = os.path.join(ROOT, end['src'])
        frame = os.path.join(tmp, 'endframe.png')
        vf = (GRADE + ',' if end.get('grade') else '') + f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
        run(['ffmpeg', '-v', 'error', '-y', '-ss', str(end.get('ss', 0)), '-i', src, '-frames:v', '1', '-vf', vf, frame])
        png = os.path.join(tmp, 'end.png'); end_png(end, frame, png)
    out = os.path.join(tmp, 'end.mp4'); dur = end.get('dur', 2.5)
    run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(dur), '-i', png, '-f', 'lavfi', '-t', str(dur),
         '-i', 'anullsrc=r=48000:cl=stereo', '-vf', f'fps={FPS},format=yuv420p,fade=t=in:d=0.25',
         '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS),
         '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-ac', '2', '-shortest', out])
    return out


def build(spec_path):
    spec = json.load(open(spec_path))
    outdir = os.path.join(ROOT, spec.get('outdir', 'out/ads2')); os.makedirs(outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        parts = [render_segment(s, tmp, i) for i, s in enumerate(spec['segments'])]
        if spec.get('end'):
            parts.append(render_end(spec['end'], tmp))
        lst = os.path.join(tmp, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
        out = os.path.join(outdir, spec['out'] + '.mp4')
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst,
             '-c:v', 'libx264', '-crf', '20', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', str(FPS),
             '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out])
    print('wrote', out)


if __name__ == '__main__':
    for p in sys.argv[1:]:
        build(p)
