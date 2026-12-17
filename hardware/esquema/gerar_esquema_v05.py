"""Gera esquema-eletrico-v05.svg (diagrama de blocos/ligações) a partir de ESQUEMA.md §3/§5 e da fiação de
../mecanica/modelo3d/fiacao-v05.json (nomes dos fios). Não é um esquema KiCad: sem passivos (ver NOTAS)."""
import json, os, html
AQUI = os.path.dirname(os.path.abspath(__file__))
fia = json.load(open(os.path.join(AQUI, "..", "mecanica", "modelo3d", "fiacao-v05.json"), encoding="utf-8"))
COR = {"vermelho": "#d62020", "preto": "#222", "verde": "#1f9d1f", "azul": "#2a4fe0", "amarelo": "#d6b400", "laranja": "#e8760c", "cinza": "#888"}
cor_net = {w["net"]: COR[w["cor"]] for w in fia["fios"]}
o = []
def box(x, y, w, h, titulo, sub=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#f6f7fa" stroke="#334" stroke-width="1.6"/>')
    o.append(f'<text x="{x+w/2}" y="{y+22}" text-anchor="middle" font-weight="700" font-size="15">{html.escape(titulo)}</text>')
    if sub: o.append(f'<text x="{x+w/2}" y="{y+39}" text-anchor="middle" font-size="11" fill="#555">{html.escape(sub)}</text>')
def pin(x, y, rot, txt, anchor):
    o.append(f'<circle cx="{x}" cy="{y}" r="3.2" fill="#334"/><text x="{x+rot}" y="{y+4}" text-anchor="{anchor}" font-size="11.5">{html.escape(txt)}</text>')
def fio(pts, net, rotulo=None, lx=None, ly=None):
    d = " ".join(f"{x},{y}" for x, y in pts); c = cor_net.get(net, "#444")
    o.append(f'<polyline points="{d}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>')
    if rotulo: o.append(f'<text x="{lx}" y="{ly}" font-size="10.5" fill="{c}" font-weight="700">{html.escape(rotulo)}</text>')

W, H = 1500, 1030
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI,Arial,sans-serif">')
o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
o.append('<text x="30" y="36" font-size="22" font-weight="700">DeskMind v0.5 — ligações do produto (puck)</text>')
o.append('<text x="30" y="58" font-size="12" fill="#555">Fonte: hardware/esquema/ESQUEMA.md §3 e §5; nomes dos fios = fiacao-v05.json (modelo 3D). Rascunho: sem passivos; pinout físico da placa TBD.</text>')
# placa
box(560, 110, 380, 560, "Waveshare ESP32-S3-LCD-1.28", "ESP32-S3 + GC9A01 + ETA6096 + LDO 3V3")
placa_esq = [("3V3", 190), ("GND", 220), ("GPIO4  I2S_BCLK", 250), ("GPIO5  I2S_WS", 280), ("GPIO13 MIC_SD", 310), ("GPIO14 AMP_DIN", 440), ("GPIO17 SD_MODE", 470), ("GND", 500)]
for t, y in placa_esq: pin(560, y, 10, t, "start")
placa_dir = [("GPIO15 PTT", 200), ("GND", 230), ("GPIO16 MUTE", 290), ("GND", 320)]
for t, y in placa_dir: pin(940, y, -10, t, "end")
pin(750, 110, 0, "", "middle"); o.append('<text x="750" y="620" text-anchor="middle" font-size="11.5">MX1.25 (P1): pino 1 = VBAT, pino 2 = GND (conferir na placa)</text>')
pin(750, 670, 0, "", "middle")
# mic
box(80, 130, 300, 230, "Mic ICS-43434 (flex EV_ICS-43434-FX)", "cauda de flex 25 mm; 6 contatos, passo 0,5")
for t, y in (("VDD", 190), ("GND + LR", 220), ("SCK", 250), ("WS", 280), ("SD", 310)): pin(380, y, -10, t, "end")
fio([(380, 190), (560, 190)], "3V3", "MIC_3V3", 430, 184); fio([(380, 220), (560, 220)], "GND", "MIC_GND", 430, 214)
fio([(380, 250), (560, 250)], "I2S_BCLK", "MIC_SCK", 430, 244); fio([(380, 280), (560, 280)], "I2S_WS", "MIC_WS", 430, 274)
fio([(380, 310), (560, 310)], "MIC_SD", "MIC_SD", 430, 304)
# amp
box(560, 760, 380, 190, "", "")
o.append('<text x="750" y="850" text-anchor="middle" font-weight="700" font-size="15">Amp MAX98357A (Adafruit #3006)</text><text x="750" y="868" text-anchor="middle" font-size="11" fill="#555">I2S classe D; VDD = VBAT</text>')
for t, x in (("VIN", 600), ("GND", 650), ("SD", 700), ("DIN", 760), ("BCLK", 820), ("LRC", 880)): 
    o.append(f'<circle cx="{x}" cy="760" r="3.2" fill="#334"/><text x="{x}" y="780" text-anchor="middle" font-size="11.5">{t}</text>')
for t, x in (("OUT+", 700), ("OUT−", 830)):
    o.append(f'<circle cx="{x}" cy="950" r="3.2" fill="#334"/><text x="{x}" y="935" text-anchor="middle" font-size="11.5">{t}</text>')
# placa -> amp
fio([(560, 440), (500, 440), (500, 720), (760, 720), (760, 760)], "AMP_DIN", "AMP_DIN", 505, 436)
fio([(560, 470), (470, 470), (470, 735), (700, 735), (700, 760)], "SD_MODE", "AMP_SD", 475, 466)
fio([(560, 500), (440, 500), (440, 750), (650, 750), (650, 760)], "GND", "AMP_GND", 445, 496)
fio([(500, 250), (500, 400), (415, 400), (415, 700), (820, 700), (820, 760)], "I2S_BCLK", "AMP_BCLK", 420, 396)
fio([(480, 280), (480, 410), (395, 410), (395, 690), (880, 690), (880, 760)], "I2S_WS", "AMP_LRC", 400, 406)
# bateria
box(80, 700, 300, 150, "LiPo 603040 800 mAh", "6 × 30 × 40 nominal; PCM (TBD)")
pin(380, 740, -10, "+ (abas)", "end"); pin(380, 790, -10, "− (abas)", "end")
fio([(380, 740), (600, 740), (600, 760)], "VBAT", "AMP_VIN_VBAT", 390, 734)
box(80, 560, 300, 60, "P1 — MX1.25 da placa", "pino 1 = VBAT, pino 2 = GND (conferir)")
fio([(380, 740), (350, 740), (350, 620)], "VBAT", None); fio([(380, 790), (320, 790), (320, 620)], "GND", None)
o.append('<circle cx="350" cy="740" r="3.2" fill="#d62020"/><text x="262" y="676" font-size="10.5" fill="#d62020" font-weight="700">BAT_POS</text><text x="226" y="694" font-size="10.5" fill="#222" font-weight="700">BAT_NEG</text>')
fio([(380, 590), (560, 590)], "VBAT", None); o.append('<text x="400" y="584" font-size="10.5" fill="#555">(VBAT/GND → placa)</text>')
# speaker
box(1120, 780, 260, 130, "Alto-falante SP-1511S-2", "8 Ω, 700 mW; 15 × 11 × 2,85")
pin(1120, 820, 10, "+", "start"); pin(1120, 870, 10, "−", "start")
fio([(700, 950), (700, 975), (1050, 975), (1050, 820), (1120, 820)], "SPK+", "SPK_POS", 960, 990)
fio([(830, 950), (830, 960), (1070, 960), (1070, 870), (1120, 870)], "SPK-", "SPK_NEG", 960, 955)
# botões
box(1110, 150, 300, 90, "Botão PTT (Omron B3F-1000)", "ativo em nível baixo; pull-up interno")
box(1110, 270, 300, 90, "Botão Mute (Omron B3F-1000)", "ativo em nível baixo; pull-up interno")
fio([(940, 200), (1110, 200)], "PTT", "PTT_SIG", 1000, 194); fio([(940, 230), (1060, 230), (1060, 225), (1110, 225)], "GND", "PTT_GND", 1000, 247)
fio([(940, 290), (1110, 290)], "MUTE", "MUTE_SIG", 1000, 284); fio([(940, 320), (1060, 320), (1060, 345), (1110, 345)], "GND", "MUTE_GND", 1000, 337)
# notas
notas = ["NOTAS", "• Não representados (TBD, sem placa de circuito definida): resistores série 33 Ω (BCLK/WS/SD/DIN), 100 kΩ (pull-down SD, pull-up SD_MODE, GAIN em VDD),",
         "  capacitores 100 nF / 1 µF / 10 µF e ferrite no VDD, PTC 1 A, TVS. Ver ESQUEMA.md §5.4–5.5 e §7.",
         "• LR do microfone ligado ao GND (canal esquerdo). GAIN do amp: 100 kΩ para VDD (+3 dB), conforme DECISOES D5.",
         "• A ordem dos pinos da placa (headers 1,27 mm) é TBD: as posições dos pads no modelo 3D são nominais.",
         "• VBAT chega ao amp direto da bateria (derivação), não pelo MX1.25."]
for k, t in enumerate(notas): o.append(f'<text x="30" y="{690+k*0 + 0}" font-size="0"></text>')
o.append('<g font-size="11.5" fill="#333">' + "".join(f'<text x="1000" y="{430+k*19}" {"font-weight=\"700\"" if k == 0 else ""}>{html.escape(t)}</text>' for k, t in enumerate(["NOTAS"] + [
    "Não representados (TBD, sem placa de circuito definida):", "resistores série 33 Ω, 100 kΩ (pull-down SD, pull-up SD_MODE,", "GAIN em VDD), capacitores 100 nF / 1 µF / 10 µF, ferrite,",
    "PTC 1 A e TVS (ESQUEMA.md §5.4–5.5 e §7).", "LR do mic no GND; GAIN do amp: 100 kΩ para VDD (+3 dB, D5).", "Ordem dos pinos dos headers da placa: TBD (pads nominais no 3D).",
    "VBAT chega ao amp por derivação da bateria, não pelo MX1.25."])) + '</g>')
o.append('</svg>')
open(os.path.join(AQUI, "esquema-eletrico-v05.svg"), "w", encoding="utf-8").write("\n".join(o))
print("gravado esquema-eletrico-v05.svg")
