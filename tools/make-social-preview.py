# Gera assets/social-preview.png (1280x640) da Fand-labs.
# Uso: python tools/make-social-preview.py
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "social-preview.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

W, H = 1280, 640
TOP = (34, 34, 38)
BOT = (15, 15, 17)


def vgradient(size, top, bottom):
    img = Image.new("RGB", (1, size[1]))
    px = img.load()
    for y in range(size[1]):
        t = y / max(1, size[1] - 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return img.resize(size)


def hgradient_bar(width, height):
    img = Image.new("RGB", (width, 1))
    px = img.load()
    stops = [(229, 72, 77), (255, 138, 92), (255, 194, 77)]
    for x in range(width):
        t = x / max(1, width - 1)
        if t < 0.5:
            a, b, u = stops[0], stops[1], t / 0.5
        else:
            a, b, u = stops[1], stops[2], (t - 0.5) / 0.5
        px[x, 0] = tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))
    return img.resize((width, height))


def font(name, size):
    for p in [rf"C:\Windows\Fonts\{name}", r"C:\Windows\Fonts\segoeuib.ttf",
              r"C:\Windows\Fonts\seguisb.ttf", r"C:\Windows\Fonts\arial.ttf"]:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


img = vgradient((W, H), TOP, BOT).convert("RGBA")

glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for i in range(60, 0, -2):
    a = int(2.2 * i * 0.55)
    gd.ellipse((W - i * 7, -i * 4, W + i * 3, H + i * 4), fill=(229, 72, 77, min(a, 60)))
img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(24)))
d = ImageDraw.Draw(img)

# marca: quadrado com pulso em gradiente
bx, by, bs = 92, 86, 132
d.rounded_rectangle((bx, by, bx + bs, by + bs), radius=28, fill=(26, 27, 31), outline=(44, 46, 52), width=3)
pts = [(bx + 22, by + 78), (bx + 44, by + 78), (bx + 56, by + 50), (bx + 70, by + 92),
       (bx + 84, by + 36), (bx + 95, by + 78), (bx + 110, by + 78)]
red, orange, warm = (229, 72, 77), (255, 138, 92), (255, 194, 77)
for i in range(len(pts) - 1):
    t = i / (len(pts) - 2)
    c = tuple(int(red[k] + (orange[k] - red[k]) * min(1, t * 2)) for k in range(3)) if t < 0.5 \
        else tuple(int(orange[k] + (warm[k] - orange[k]) * (t - 0.5) * 2) for k in range(3))
    d.line([pts[i], pts[i + 1]], fill=c, width=8, joint="curve")
d.ellipse((bx + 79, by + 31, bx + 95, by + 47), fill=warm)

f_title = font("seguib.ttf", 84)
f_sub = font("segoeui.ttf", 30)
f_meta = font("segoeuib.ttf", 22)
white = (242, 242, 240, 255)
gray = (163, 167, 176, 255)
accent = (255, 138, 92, 255)

d.text((88, 264), "Fand-labs", font=f_title, fill=white)
d.text((92, 388), "Independent open-source software lab", font=f_sub, fill=gray)
d.text((92, 446), "RedCore  ·  VeloCopy  ·  Windows tools  ·  MIT", font=f_meta, fill=accent)
d.text((92, 512), "github.com/Fand-labs", font=f_meta, fill=gray)

img.alpha_composite(hgradient_bar(W, 6).convert("RGBA"), (0, H - 6))
img.convert("RGB").save(OUT, "PNG")
print("gerado:", OUT)
