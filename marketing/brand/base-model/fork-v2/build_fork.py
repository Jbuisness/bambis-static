"""Fork model v2 from Jonathan's photos (2026-12-17).

Head + neck: src/fork-photo-6.jpg (sharp close-up, clean against the wall down to y~1500).
Handle below the fingers is rebuilt from the clean neck texture, stretched along the grain,
with the taper and length measured on src/fork-photo-7.jpg (whole fork, x1.55 scale).
Out: fork.png (RGBA cutout, vertical, tines up).
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps, ImageFilter
from scipy import ndimage as ndi
from skimage import color

HERE = Path(__file__).parent
im = ImageOps.exif_transpose(Image.open(HERE / "src/fork-photo-6.jpg")).convert("RGB")
raw = np.asarray(im).astype(float)
# white balance off the wall: make it read as a bright warm white, which lifts the fork to daylight colour
wall = np.median(raw[100:300, 1000:1400].reshape(-1, 3), 0)
gain = np.array([246, 243, 236]) / wall
bal = np.clip(raw * gain, 0, 255)
im = Image.fromarray(bal.astype("uint8"))
a = np.asarray(raw).astype(float) / 255   # segment on the original (unchanged chroma ratios)
lab = color.rgb2lab(a); L, A, B = lab[..., 0], lab[..., 1], lab[..., 2]
C = np.hypot(A, B)

# soft membership: bamboo is yellow (b high) vs neutral grey wall
score = np.clip((B - 9) / 10, 0, 1) * (A < B * .9)
m = score > .5
CUT = 1500                       # below this the fingers start
m[CUT:] = False
m = ndi.binary_opening(m, iterations=2)
lbl, k = ndi.label(m); sizes = ndi.sum(m, lbl, range(1, k + 1)); m = lbl == (np.argmax(sizes) + 1)
m = ndi.binary_fill_holes(m) | (m)
# keep the tine gaps open: fill_holes doesn't close them because they reach the top edge

# straighten: fit the neck centre line (rows 1150-1490) and rotate it vertical
rows = np.arange(1150, 1490)
cent = np.array([np.where(m[y])[0].mean() for y in rows])
slope = np.polyfit(rows, cent, 1)[0]
ang = np.degrees(np.arctan(slope))
alpha = Image.fromarray((m * 255).astype("uint8"))
img = im.copy(); img.putalpha(alpha)
img = img.rotate(-ang, resample=Image.BICUBIC, center=(cent.mean(), rows.mean()))
arr = np.asarray(img).astype(float)
msk = arr[..., 3] > 128
print(f"rotated {ang:.2f} deg")

top = np.where(msk.any(1))[0].min()
bot = 1300                        # handle synthesis starts here; real neck crossfades out by 1480
REAL_END = 1480
# neck texture: resample each clean row 1180..bot to a fixed width so it can be stretched
tex_rows = range(1180, REAL_END)
TW = 256
tex = []
for y in tex_rows:
    xs = np.where(msk[y])[0]
    x0, x1 = xs.min() + 2, xs.max() - 2
    line = arr[y, x0:x1 + 1, :3]
    idx = np.linspace(0, line.shape[0] - 1, TW)
    tex.append(np.stack([np.interp(idx, np.arange(line.shape[0]), line[:, c]) for c in range(3)], -1))
tex = np.array(tex)                     # (rows, TW, 3)
# bamboo grain runs straight: smooth along the grain so stretched rows don't wobble
tex = ndi.gaussian_filter1d(tex, 14, axis=0, mode='reflect')
w_bot = np.where(msk[REAL_END - 1])[0]; cx = (w_bot.min() + w_bot.max()) / 2; w0 = w_bot.max() - w_bot.min()
wb = np.where(msk[bot])[0]; w0b = wb.max() - wb.min()

SCALE = 335 / 216                        # photo 6 px per photo 7 px (head width)
length = 1446 * SCALE                    # tip to end, from photo 7
end = int(top + length); w1 = 209
H = end + 40; W = arr.shape[1]
out = np.zeros((H, W, 4))
real = arr.copy()
n = end - bot
# stretch the texture along the grain; vary row sampling slowly so it doesn't look tiled
src_y = np.linspace(0, tex.shape[0] - 1, n)
for i in range(n):
    y = bot + i
    w = w0b + (w1 - w0b) * (i / n)
    x0 = cx - w / 2
    xs = np.arange(int(np.floor(x0)), int(np.ceil(x0 + w)) + 1)
    u = np.clip((xs - x0) / w, 0, 1) * (TW - 1)
    row = tex[int(src_y[i])]
    rgb = np.stack([np.interp(u, np.arange(TW), row[:, c]) for c in range(3)], -1)
    cov = np.clip(np.minimum(xs - x0 + .5, x0 + w - xs + .5), 0, 1)
    out[y, xs, :3] = rgb; out[y, xs, 3] = 255 * cov
synth = out.copy()
out[:] = 0
out[:bot] = real[:bot]
for y in range(bot, end + 40):
    t = np.clip((y - bot) / (REAL_END - bot), 0, 1)
    if y < REAL_END:
        out[y] = real[y] * (1 - t) + synth[y] * t
    else:
        out[y] = synth[y]
# rounded end corners
r = 26
for i in range(r):
    y = end - r + i
    dy = i + .5
    inset = r - np.sqrt(max(r * r - dy * dy, 0))
    w = w1; x0 = cx - w / 2
    xs = np.arange(int(x0) - 2, int(x0 + w) + 3)
    cov = np.clip(np.minimum(xs - (x0 + inset) + .5, (x0 + w - inset) - xs + .5), 0, 1)
    out[y, xs, 3] = np.minimum(out[y, xs, 3], 255 * cov)
out[end:, :, 3] = 0
# edge clean-up: shave 1px of wall-coloured fringe, then feather
al = Image.fromarray(out[..., 3].astype("uint8")).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9))
res = Image.fromarray(np.clip(out[..., :3], 0, 255).astype("uint8")); res.putalpha(al)
res = res.crop(al.getbbox())
res.save(HERE / "fork.png")
print("fork.png", res.size)
