"""Retoque da cena e2 (fontes): tira as letras A e I do topo, que passam atrás do @ da moldura."""
import numpy as np
from PIL import Image, ImageDraw
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # motor/ desta skill
from limpa_recorte import gauss

# pasta das cenas (no exemplo original: testes/cliente-augusto/cenas-estudio/ no SSD do Augusto)
D = (sys.argv[1].rstrip("/") + "/") if len(sys.argv) > 1 else "cenas-estudio/"
foto = np.asarray(Image.open(D + "_bruto/e2-fontes.jpg").convert("RGB")).astype(np.float64) / 255
H, W, _ = foto.shape
pol = [(88, 0), (332, 0), (332, 44), (326, 70), (304, 74), (276, 80), (226, 70), (194, 66), (188, 80), (178, 94), (156, 94), (100, 90), (88, 72)]
m = Image.new("L", (W, H), 0)
ImageDraw.Draw(m).polygon(pol, fill=255)
R = gauss(np.asarray(m).astype(np.float64) / 255, 2.0)

# papel claro (sem letra e sem sombra) ao redor, para ajustar o gradiente
r, g, b = foto[..., 0], foto[..., 1], foto[..., 2]
papel_px = (b > g + 0.04) & (r > g) & (foto.max(-1) > 0.2) & (R < 0.01)
yy, xx = np.mgrid[0:H, 0:W]
jan = papel_px & (xx < 520) & (yy < 330)
def base(x, y):
    x = (x - 200) / 200; y = (y - 100) / 150
    return np.stack([np.ones_like(x), x, y, x * x, x * y, y * y], -1)
A = base(xx[jan].astype(float), yy[jan].astype(float))
Bt = base(xx.astype(float), yy.astype(float))
fundo = np.empty_like(foto)
for c in range(3):
    coef, *_ = np.linalg.lstsq(A, foto[..., c][jan], rcond=None)
    fundo[..., c] = Bt @ coef
# textura: alta frequência de um retalho limpo (x 0-84, y 0-140), repetida
alta = foto - np.dstack([gauss(foto[..., c], 5) for c in range(3)])
ret = alta[0:140, 0:84]
tex = np.tile(ret, (H // 140 + 1, W // 84 + 1, 1))[:H, :W]
papel = fundo + tex
nova = foto * (1 - R[..., None]) + papel * R[..., None]
Image.fromarray((np.clip(nova, 0, 1) * 255 + 0.5).astype(np.uint8)).save(D + "e2-fontes.jpg", quality=95)
print("ok")
