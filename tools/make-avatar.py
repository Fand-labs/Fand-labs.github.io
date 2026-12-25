# Gera assets/avatar.png (1024x1024) — avatar do perfil Fand-labs.
# Fundo grafite + pulso em gradiente vermelho -> laranja -> amarelo (mesmo logo do site).
# Uso: python tools/make-avatar.py
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "avatar.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

S = 2048          # supersampling
N = S // 2        # final 1024
BG = (23, 24, 27)
RED, ORANGE, WARM = (229, 72, 77), (255, 138, 92), (255, 194, 77)

img = Image.new("RGB", (S, S), BG).convert("RGBA")

# brilho quente suave no topo
glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse((-S * 0.2, -S * 0.55, S * 1.2, S * 0.45), fill=(229, 72, 77, 90))
img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(S * 0.09)))

# pulso (mesma geometria do assets/logo.svg, viewBox 512 escalado x4)
k = 4.0
pts = [(96, 340), (180, 340), (214, 236), (262, 388), (306, 168), (346, 340), (416, 340)]
pts = [(x * k, y * k) for x, y in pts]
stroke = int(30 * k)

d = ImageDraw.Draw(img)


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


# comprimento total para mapear o gradiente
seglen = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
total = sum(seglen)
acc = 0.0
for i in range(len(pts) - 1):
    x0, y0 = pts[i]
    x1, y1 = pts[i + 1]
    steps = max(2, int(seglen[i] / 6))
    for s in range(steps):
        t0 = acc / total + (s / steps) * (seglen[i] / total)
        t1 = acc / total + ((s + 1) / steps) * (seglen[i] / total)
        for t, seg in ((t0, (s, s + 1)), (t1, (s, s + 1))):
            pass
        # trecho entre t0 e t1
        ax = x0 + (x1 - x0) * (s / steps)
        ay = y0 + (y1 - y0) * (s / steps)
        bx = x0 + (x1 - x0) * ((s + 1) / steps)
        by = y0 + (y1 - y0) * ((s + 1) / steps)
        tm = (t0 + t1) / 2
        if tm < 0.5:
            col = mix(RED, ORANGE, tm / 0.5)
        else:
            col = mix(ORANGE, WARM, (tm - 0.5) / 0.5)
        d.line((ax, ay, bx, by), fill=col, width=stroke)
        r = stroke / 2
        d.ellipse((ax - r, ay - r, ax + r, ay + r), fill=col)
        d.ellipse((bx - r, by - r, bx + r, by + r), fill=col)
    acc += seglen[i]

# ponto de destaque (mesma posicao do circulo do logo)
cx, cy = 306 * k, 168 * k
r = 20 * k
d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=WARM + (255,))

img = img.resize((N, N), Image.LANCZOS)
img.convert("RGB").save(OUT, "PNG")
print("gerado:", OUT, img.size)
