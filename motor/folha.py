#!/usr/bin/env python3
"""super-carrossel · folha de conferência: todos os slides lado a lado, numerados.
Uso: python3 folha.py <pasta-do-carrossel ou pasta png/> [saida.jpg] [--largura 300]
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

args = [a for a in sys.argv[1:] if not a.startswith("--")]
if not args:
    sys.exit(__doc__)
largura = int(sys.argv[sys.argv.index("--largura") + 1]) if "--largura" in sys.argv else 300
pasta = Path(args[0])
if (pasta / "png").is_dir():
    pasta = pasta / "png"
pngs = sorted(p for p in pasta.glob("slide-*.png") if not p.name.startswith("._"))
if not pngs:
    sys.exit(f"✗ nenhum slide-*.png em {pasta}")
saida = Path(args[1]) if len(args) > 1 and not args[1].isdigit() else pasta.parent / "folha.jpg"
alt = int(largura * 1350 / 1080)
por_linha = min(len(pngs), 5)
linhas = (len(pngs) + por_linha - 1) // por_linha
folha = Image.new("RGB", (por_linha * (largura + 12) + 12, linhas * (alt + 34) + 12), "#e9e9e9")
d = ImageDraw.Draw(folha)
for i, p in enumerate(pngs):
    im = Image.open(p).convert("RGB").resize((largura, alt), Image.LANCZOS)
    x, y = 12 + (i % por_linha) * (largura + 12), 12 + (i // por_linha) * (alt + 34)
    d.text((x, y), p.stem.replace("slide-", ""), fill="#c00")
    folha.paste(im, (x, y + 18))
folha.save(saida, quality=85)
print(f"✓ {saida}")
