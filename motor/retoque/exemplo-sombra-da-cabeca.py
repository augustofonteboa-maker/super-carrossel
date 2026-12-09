"""Retoque da cena e8 (CTA): troca a sombra dura atrás da cabeça por papel roxo com sombra suave; recorte cortado na borda real."""
import numpy as np
from PIL import Image, ImageDraw
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # motor/ desta skill
from limpa_recorte import gauss, limpa

# pasta das cenas (no exemplo original: testes/cliente-augusto/cenas-estudio/ no SSD do Augusto)
D = (sys.argv[1].rstrip("/") + "/") if len(sys.argv) > 1 else "cenas-estudio/"
foto = np.asarray(Image.open(D + "_bruto/e8-cta.jpg").convert("RGB")).astype(np.float64) / 255
alfa = np.asarray(Image.open(D + "_bruto/e8-cta-recorte.png").convert("RGBA"))[..., 3].astype(np.float64) / 255
H, W = alfa.shape

# borda real da cabeça (lado direito): tudo à direita desta linha, entre y 660 e 1010, é sombra no papel
borda = [(392, 660), (398, 700), (412, 740), (420, 790), (423, 835), (428, 865), (427, 885), (418, 905), (409, 930),
         (403, 958), (398, 985), (392, 1010), (383, 1032), (378, 1048), (379, 1068), (385, 1088)]
pol = borda + [(640, 1088), (640, 660)]
# sombra do dedo no papel: a faixa difusa acima do dedo, até x≈585 (o dedo termina em x≈528)
dedo = [(505, 1146), (560, 1146), (605, 1196), (605, 1262), (548, 1262), (534, 1250), (532, 1238), (527, 1227),
        (519, 1218), (508, 1210), (500, 1192)]
m = Image.new("L", (W, H), 0)
ImageDraw.Draw(m).polygon(pol, fill=255)
ImageDraw.Draw(m).polygon(dedo, fill=255)
R = np.asarray(m).astype(np.float64) / 255
Rs = gauss(R, 1.2)  # borda do corte com 1 px de suavidade

# papel limpo: superfície suave (polinômio de grau 2) ajustada no fundo verdadeiro ao redor (fora do recorte e fora de R)
limpo = (alfa < 0.03) & (R < 0.01)
yy, xx = np.mgrid[0:H, 0:W]
jan = limpo & (xx > 300) & (xx < 900) & (yy > 450) & (yy < 1250)
def base(x, y):
    x = (x - 600) / 300; y = (y - 850) / 400
    return np.stack([np.ones_like(x), x, y, x * x, x * y, y * y], -1)
A = base(xx[jan].astype(float), yy[jan].astype(float))
fundo = np.empty_like(foto)
Btodo = base(xx.astype(float), yy.astype(float))
for c in range(3):
    coef, *_ = np.linalg.lstsq(A, foto[..., c][jan], rcond=None)
    fundo[..., c] = Btodo @ coef
# textura do papel copiada de 140 px à direita (papel limpo), sem a cor média
alta = foto - np.dstack([gauss(foto[..., c], 6) for c in range(3)])
textura = np.roll(alta, -140, axis=1)
papel = fundo + textura

# sombra suave no lugar da dura: a forma da sombra original, bem desfocada e mais clara
escuro = ((foto.max(-1) < 0.2) & (R > 0.5)).astype(np.float64)
sombra = np.clip(gauss(escuro, 22) * 0.42, 0, 0.42)
papel = papel * (1 - sombra[..., None])

nova = foto * (1 - Rs[..., None]) + papel * Rs[..., None]
Image.fromarray((np.clip(nova, 0, 1) * 255 + 0.5).astype(np.uint8)).save(D + "e8-cta.jpg", quality=95)

# recorte: o do Vision menos a sombra
a2 = alfa * (1 - Rs)
# entre o ombro e o dedo: tira por cor a meia-sombra arroxeada no papel; o preto neutro da blusa fica
zona = Image.new("L", (W, H), 0)
ImageDraw.Draw(zona).polygon([(455, 1105), (620, 1105), (620, 1270), (455, 1270)], fill=255)
Z = gauss(np.asarray(zona).astype(np.float64) / 255, 2.0)
r_, g_, b_ = foto[..., 0], foto[..., 1], foto[..., 2]
pele = (r_ > 0.35) & (r_ > b_ + 0.08)
roxo = np.clip(((b_ - g_) - 0.012) / 0.03, 0, 1) * (~pele)
a2 = a2 * (1 - Z * roxo)
rgba = np.dstack([foto, a2])
Image.fromarray((np.clip(rgba, 0, 1) * 255 + 0.5).astype(np.uint8)).save(D + "_bruto/e8-cta-recorte-sem-sombra.png")
limpa(D + "_bruto/e8-cta-recorte-sem-sombra.png", D + "e8-cta-recorte.png", choke=2)
print("ok")
