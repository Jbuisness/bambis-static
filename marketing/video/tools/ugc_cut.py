#!/usr/bin/env python3
"""UGC Studio editor: cut Veo clips into a 9:16 UGC video with TikTok-native captions.

usage: ugc_cut.py spec.json   (needs Pillow)

spec = {
  "out": "out/ugc/V1-hosting.mp4",            # relative to marketing/video
  "clips": [{"src": "out/ugc/raw/v1a.mp4", "ss": 0.0, "to": 6.2},          # kept audio (voice + room tone)
            {"img": "out/ugc/stills/cut-plastic-snap.jpg", "dur": 1.2,     # still punch-in
             "zoom": 1.12,                                                 # slow push to this zoom (1 = static)
             "audio": {"src": "out/ugc/raw/v2a.mp4", "ss": 3.0}}, ...],    # borrow audio; omit for silence
  "captions": [{"t0": 0.0, "t1": 1.8, "text": "20 kids. 1 cake.", "style": "pill"}, ...]
               # times on the final timeline; style: "pill" (black on white box) | "outline" (white, black stroke)
}
Captions sit in the 9:16 safe zone (centre ~y 1180; clear of top 260 px, bottom 480 px, right 140 px).
No text is AI-generated; no end card.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
W, H, FPS = 1080, 1920, 30
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
SAFE_L, SAFE_R = 90, W - 150
CY = 1180


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit('ffmpeg failed:\n' + ' '.join(cmd) + '\n' + r.stderr[-3000:])


def wrap(d, text, font, width):
    lines = []
    for part in text.split('\n'):
        line = ''
        for w in part.split():
            t = (line + ' ' + w).strip()
            if d.textlength(t, font=font) <= width or not line:
                line = t
            else:
                lines.append(line); line = w
        lines.append(line)
    return lines


def caption_png(text, style, path, size=68):
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, size)
    lines = wrap(d, text, f, SAFE_R - SAFE_L - 60)
    lh = int(size * 1.25)
    top = CY - lh * len(lines) // 2
    cx = (SAFE_L + SAFE_R) // 2
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        x, y = cx - tw / 2, top + i * lh
        if style == 'pill':
            pad = 22
            d.rounded_rectangle([x - pad, y - 10, x + tw + pad, y + lh - 4], radius=18, fill=(255, 255, 255, 245))
            d.text((x, y), ln, font=f, fill=(15, 15, 15))
        else:
            d.text((x, y), ln, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
    img.save(path)


def main(spec_path):
    spec = json.load(open(spec_path))
    out = os.path.join(ROOT, spec['out'])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = tempfile.mkdtemp()
    cmd = ['ffmpeg', '-y', '-loglevel', 'error']
    vin, ain, k = [], [], 0          # input index of each segment's video / audio
    for c in spec['clips']:
        if 'img' in c:
            d = float(c['dur'])
            cmd += ['-loop', '1', '-framerate', str(FPS), '-t', str(d), '-i', os.path.join(ROOT, c['img'])]
            vin.append(k); k += 1
            a = c.get('audio')
            if a:
                cmd += ['-ss', str(a.get('ss', 0)), '-t', str(d), '-i', os.path.join(ROOT, a['src'])]
            else:
                cmd += ['-f', 'lavfi', '-t', str(d), '-i', 'anullsrc=r=48000:cl=stereo']
            ain.append(k); k += 1
        else:
            cmd += ['-ss', str(c['ss']), '-to', str(c['to']), '-i', os.path.join(ROOT, c['src'])]
            vin.append(k); ain.append(k); k += 1
    n = len(spec['clips'])
    caps = spec.get('captions', [])
    for i, cp in enumerate(caps):
        p = os.path.join(tmp, f'cap{i}.png')
        caption_png(cp['text'], cp.get('style', 'pill'), p, cp.get('size', 68))
        cmd += ['-loop', '1', '-i', p]
    fc = []
    for i, c in enumerate(spec['clips']):
        if 'img' in c:
            fr = max(1, round(float(c['dur']) * FPS)); z = float(c.get('zoom', 1.0))
            fc.append(f"[{vin[i]}:v]scale={2*W}:{2*H}:force_original_aspect_ratio=increase,crop={2*W}:{2*H},"
                      f"zoompan=z='1+({z}-1)*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
                      f"trim=end_frame={fr},setsar=1,format=yuv420p[v{i}]")
        else:
            fc.append(f"[{vin[i]}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p[v{i}]")
        fc.append(f"[{ain[i]}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
    fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[vc][ac]')
    last = 'vc'
    for i, cp in enumerate(caps):
        fc.append(f"[{last}][{k + i}:v]overlay=0:0:enable='between(t,{cp['t0']},{cp['t1']})':shortest=1[o{i}]")
        # caption inputs start after the segment inputs
        last = f'o{i}'
    fc.append("[ac]loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    cmd += ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-map', '[aout]',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS),
            '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out]
    run(cmd)
    print(out)


if __name__ == '__main__':
    for s in sys.argv[1:]:
        main(s)
