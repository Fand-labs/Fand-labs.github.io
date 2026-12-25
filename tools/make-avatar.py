# Gera assets/avatar.png (1024x1024) a partir de assets/logo.svg (icone da marca Fand-labs).
# Uso: python tools/make-avatar.py   (precisa de Node e do pacote @resvg/resvg-js)
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG = ROOT / "assets" / "logo.svg"
OUT = ROOT / "assets" / "avatar.png"

JS = (
    "const {Resvg}=require('@resvg/resvg-js');const fs=require('fs');"
    "const r=new Resvg(fs.readFileSync(process.argv[1],'utf8'),{fitTo:{mode:'width',value:1024}});"
    "fs.writeFileSync(process.argv[2],r.render().asPng());"
)
subprocess.run(["node", "-e", JS, str(SVG), str(OUT)], check=True)
print("gerado:", OUT)
