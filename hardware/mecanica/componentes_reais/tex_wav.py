# -*- coding: utf-8 -*-
"""Texturas do dorso da Waveshare ESP32-S3-LCD-1.28 a partir da foto oficial da wiki (fotos_referencia/waveshare_dorso_cotas.png, vista de cima do lado dos componentes).
Calibração (verificada por sobreposição com o STEP oficial): px = 476 + 13,55·x ; py = 404 + 13,55·y (x,y do STEP, y para baixo na foto); 27,00 mm entre os eixos dos headers = 366 px.
Saída: texturas/pcb_dorso.png (foto SEM os componentes: bbox de cada componente do STEP apagado com a cor da máscara) e texturas/comp_dorso.png (foto completa, para os chips/conectores).
Cobertura: x -18,5..18,5; y -21,4..18,5 ; 40 px/mm; linha de baixo = y mínimo (v=0 = y mínimo)."""
import json, os
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
SRC = Image.open(os.path.join(D, "fotos_referencia", "waveshare_dorso_cotas.png")).convert("RGB")
K, PX0, PY0 = 13.55, 476.0, 404.0
XA, XB, YA, YB, PPM = -18.5, 18.5, -21.4, 18.5, 40
W, H = int((XB-XA)*PPM), int((YB-YA)*PPM)
# saída (c, r): x = XA + c/PPM ; y = YB - r/PPM  (topo = y máximo)  ->  px = PX0 + K x ; py = PY0 + K y
a = K/PPM
coef = (a, 0, PX0 + K*XA, 0, -a, PY0 + K*YB)
foto = SRC.transform((W, H), Image.AFFINE, coef, resample=Image.BICUBIC)
# cor da máscara: mediana de pixels azuis da placa em áreas livres (entre trilhas)
cor = (30, 90, 165)
pcb = foto.copy(); d = ImageDraw.Draw(pcb)
for xmin, xmax, ymin, ymax, zmin, zmax, v in json.load(open(os.path.join(D, "wav2_bboxes.json"))):
    if v > 1000: continue
    m = 0.10
    c0, c1 = (xmin-m-XA)*PPM, (xmax+m-XA)*PPM; r0, r1 = (YB-(ymax+m))*PPM, (YB-(ymin-m))*PPM
    d.rectangle((c0, r0, c1, r1), fill=cor)
import numpy as np
A_ = np.asarray(pcb).astype(int); hh, ww = A_.shape[:2]
cc, rr = np.meshgrid(np.arange(ww), np.arange(hh)); xx = XA + cc/PPM; yy = YB - rr/PPM; dist = np.hypot(xx, yy)
branco = (A_.min(axis=2) > 165) & (dist > 17.6)                      # fundo branco da foto além da borda da placa (e riscos de cota) -> cor da máscara
A_[branco] = cor
pcb = Image.fromarray(A_.astype("uint8")).filter(ImageFilter.GaussianBlur(0.4))
os.makedirs(os.path.join(D, "texturas"), exist_ok=True)
# o Blender lê v=0 na linha de BAIXO: a imagem já está com y máximo no topo (v=1) -> y cresce com v
pcb.save(os.path.join(D, "texturas", "pcb_dorso.png")); foto.save(os.path.join(D, "texturas", "comp_dorso.png"))
json.dump({"X0": XA, "X1": XB, "Y0": YA, "Y1": YB}, open(os.path.join(D, "texturas", "mapa.json"), "w"))
print("TEX OK", W, H)
