"""Gera gabaritos 1:1 (SVG em mm, A4) para o mockup de cartolina do puck e do dock (layout v0.4).

Imprimir a 100% (sem 'ajustar à página'); conferir a régua de 50 mm. Cotas vêm de
PARAMETROS-CARCACA.md / layout_v01.py. Antena cerâmica e espessura T da placa: em aberto.
Saída: ../mockup/gabarito-puck-A4.svg e ../mockup/gabarito-dock-A4.svg
"""
import math, os

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, "..", "mockup")
D, H_INT_WALL = 60.0, 22.0
JANELA = 33.4
PLACA_D, USB_W, USB_SAIDA = 36.5, 12.81, 3.0
# dock (cinemática: a=20, pé aberto b=35, theta=67,5° -> escora 31,9 (CAD com dobradiça, eixo 3,6 acima da face traseira; pé no canal); pé fechado a 51,9)
BASE = 65.0
ESCORA_L = 31.9
FENDA_INI, FENDA_FIM = 35.0, 51.9

def svg_abre(titulo):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" '
            f'font-family="sans-serif" font-size="3">',
            '<rect width="210" height="297" fill="white"/>',
            f'<text x="10" y="8" font-size="4.5">{titulo}</text>',
            '<text x="10" y="13">Imprimir a 100% (sem ajustar à página). Conferir a régua de 50 mm no rodapé. '
            'Linha cheia = cortar; tracejada = dobrar; furos = alfinete.</text>']

def corte(d, extra=""):
    return f'<path d="{d}" fill="none" stroke="#000" stroke-width="0.3" {extra}/>'

def dobra(d):
    return f'<path d="{d}" fill="none" stroke="#c00" stroke-width="0.25" stroke-dasharray="2 1.2"/>'

def circ(cx, cy, r, extra='stroke="#000"'):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke-width="0.3" {extra}/>'

def rect(x, y, w, h, extra='stroke="#000"'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke-width="0.3" {extra}/>'

def txt(x, y, t):
    return f'<text x="{x}" y="{y}">{t}</text>'

def regua(x, y):
    o = [f'<line x1="{x}" y1="{y}" x2="{x+50}" y2="{y}" stroke="#000" stroke-width="0.4"/>']
    for k in range(0, 51, 10):
        o.append(f'<line x1="{x+k}" y1="{y-1.5}" x2="{x+k}" y2="{y+1.5}" stroke="#000" stroke-width="0.3"/>')
    o.append(txt(x, y+5, "régua: 50 mm"))
    return o

def pagina_puck():
    s = svg_abre("DeskMind — gabarito do puck (layout v0.4)")
    # tampa da frente: disco Ø60 com janela Ø33,4 e entalhe USB (esquerda, 13,8 de largura)
    cx, cy = 40, 45
    s += [circ(cx, cy, D/2), circ(cx, cy, JANELA/2),
          rect(cx-D/2-1, cy-6.9, 6, 13.8, 'stroke="#000" stroke-dasharray="1 1"'),
          txt(cx-22, cy+36, "FRENTE: disco Ø60 + janela Ø33,4"), txt(cx-22, cy+39.5, "(entalhe USB à esquerda, 13,8 mm)")]
    # tampa traseira: disco Ø60 + 4 pontos das bossas (r=27 em 55,135,245,305) + alça 160
    cx2 = 110
    s += [circ(cx2, cy, D/2)]
    for a in (40, 130, 195, 335):
        x, y = cx2 + 27*math.sin(math.radians(a)), cy - 27*math.cos(math.radians(a))
        s += [circ(round(x, 2), round(y, 2), 1.6, 'stroke="#c00"')]
    xa, ya = cx2 + 27*math.sin(math.radians(160)), cy - 27*math.cos(math.radians(160))
    s += [circ(round(xa, 2), round(ya, 2), 1.75), txt(cx2-22, cy+36, "TRASEIRA: disco Ø60; furos = bossas M2; alça Ø3,5")]
    # corpo: faixa de 188,5 x 22 (+5 de aba)
    per = math.pi*D
    s += [rect(8, 95, round(per, 1), H_INT_WALL), rect(8+per, 95, 5, H_INT_WALL, 'stroke="#000" stroke-dasharray="1 1"'),
          txt(8, 122, f"PAREDE: faixa {per:.1f} x {H_INT_WALL:.0f} mm (+ aba de 5); enrolar e colar; tampas por cima")]
    # gabaritos de peças (camada de baixo para cima)
    y0 = 140
    s += [txt(8, y0-3, "Peças em escala (recortar e posicionar dentro do puck; marcar centro nas coordenadas do PARAMETROS-CARCACA):")]
    # placa Ø36,5 + aba USB
    px, py = 30, y0+25
    s += [circ(px, py, PLACA_D/2), rect(px-PLACA_D/2-USB_SAIDA+0.2, py-USB_W/2, USB_SAIDA+3, USB_W, 'stroke="#000"'),
          circ(px, py, 32.4/2, 'stroke="#06c" stroke-dasharray="1 1"'), txt(px-17, py+25, "placa Ø36,5 + USB-C (tela Ø32,4)")]
    # bateria 31 x 41, amp 19,4 x 17,8, speaker 15x11, mic 6,2x3,5, botões 6x6
    s += [rect(62, y0+4, 31, 41), txt(62, y0+49, "bateria 603040 31x41")]
    s += [rect(100, y0+4, 19.4, 17.8), txt(100, y0+26, "amp 19,4x17,8")]
    s += [rect(100, y0+32, 15, 11), txt(100, y0+47, "speaker 15x11")]
    s += [rect(130, y0+4, 6.2, 3.5), txt(130, y0+12, "mic flex 6,2x3,5")]
    s += [rect(130, y0+20, 6, 6), rect(140, y0+20, 6, 6), txt(130, y0+31, "botões 6x6 (2)")]
    s += regua(10, 285)
    s.append("</svg>")
    return "\n".join(s)

def pagina_dock():
    s = svg_abre("DeskMind — gabarito do dock (cinemática da escora)")
    # base 65 x 65 com fenda de 3 mm entre 35 e 53 mm da dobradiça (borda frontal = y0)
    x0, y0 = 20, 25
    s += [rect(x0, y0, BASE, BASE),
          dobra(f"M{x0} {y0} L{x0+BASE} {y0}"), txt(x0, y0-2, "borda frontal = eixo da dobradiça (puck)"),
          rect(x0+BASE/2-1.5, y0+FENDA_INI, 3, FENDA_FIM-FENDA_INI, 'stroke="#000"'),
          txt(x0+BASE/2+3, y0+FENDA_INI+4, "fenda 35→52 mm (pé da escora)"),
          txt(x0, y0+BASE+5, "BASE 65x65 (espessura 8: colar 3 camadas de cartolina)")]
    # escora: 33 mm de furo a furo, 8 de largura
    ex, ey = 110, 25
    s += [rect(ex, ey, ESCORA_L+8, 8), circ(ex+4, ey+4, 1.0), circ(ex+4+ESCORA_L, ey+4, 1.0),
          txt(ex, ey+13, f"ESCORA: furo a furo {ESCORA_L:.0f} mm"), txt(ex, ey+17, "(pivô no puck a 20 mm da dobradiça)")]
    # puck de referência (vista lateral simplificada)
    s += [txt(10, 105, "Vista lateral (conferir à mão):"),
          txt(10, 110, "aberto: puck a 67,5° da base; pé da escora a 35 mm da dobradiça;"),
          txt(10, 114, "fechado: puck deitado sobre a base; pé a 51,9 mm (dentro da fenda)."),
          txt(10, 118, "Altura do topo do puck aberto: ~72 mm (com a espessura); pilha fechada: ~30 mm (+ anel 0–4).")]
    s += regua(10, 285)
    s.append("</svg>")
    return "\n".join(s)

if __name__ == "__main__":
    os.makedirs(SAIDA, exist_ok=True)
    for nome, f in (("gabarito-puck-A4.svg", pagina_puck), ("gabarito-dock-A4.svg", pagina_dock)):
        with open(os.path.join(SAIDA, nome), "w", encoding="utf-8") as fh:
            fh.write(f())
        print("gravado", nome)
