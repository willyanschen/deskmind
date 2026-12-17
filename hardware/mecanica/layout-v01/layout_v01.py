"""Layout interno v0.2 do puck DeskMind (PROPOSTA verificável, não é o modelo final).

Sistema: X à direita de quem olha a tela; Y para cima (puck em pé); Z da face
traseira externa (z=0) para a tela. Unidades: mm. Origem no eixo do puck.
Cada cota tem fonte em FONTES. Uso: python layout_v01.py -> imprime verificações
e grava topo_M.svg / topo_R.svg ao lado do script.
"""
import math

FOLGA = 0.5
TD = 5.1  # tela: PCB 1,6 + pilha até Z=3,95 no STEP da Waveshare (estimativa; ver PROJETO-CARCACA §8)

def opcao(nome, D_ext, H_ext, parede, tampa, td=TD, y_bat=0.0):
    return dict(nome=nome, D_ext=D_ext, H_ext=H_ext, w=parede, cap=tampa, td=td,
                R=D_ext/2-parede, Hin=H_ext-2*tampa, y_bat=y_bat)

OPCOES = {
    "M": opcao("M — D6 anterior Ø58×20 (parede 2,5; tampas 2,5)", 58, 20, 2.5, 2.5),
    "R": opcao("R — aprovada Ø60×22 (parede 2,0; tampas 1,5)", 60, 22, 2.0, 1.5),
}

def rect(cx, cy, w, h): return ("rect", cx, cy, w, h)

def rectp(ang, rc, w, d):
    """Retângulo na parede: ângulo horário a partir do topo, raio do centro, w tangencial, d radial."""
    a = math.radians(ang); px, py = math.sin(a), math.cos(a); tx, ty = math.cos(a), -math.sin(a)
    cx, cy = rc*px, rc*py
    P = [(cx+sx*w/2*tx+sy*d/2*px, cy+sx*w/2*ty+sy*d/2*py) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return ("poly", cx, cy, w, d, P)

def pts(s):
    if s[0] == "poly": return s[5]
    _, cx, cy, w, h = s
    return [(cx+sx*w/2, cy+sy*h/2) for sx in (-1, 1) for sy in (-1, 1)]

def folga_parede(s, R): return R - max(math.hypot(x, y) for x, y in pts(s))

def _sat(P, Q):
    for poly in (P, Q):
        for i in range(len(poly)):
            x1, y1 = poly[i]; x2, y2 = poly[(i+1) % len(poly)]; nx, ny = y1-y2, x2-x1
            pa = [nx*x+ny*y for x, y in P]; pb = [nx*x+ny*y for x, y in Q]
            if max(pa) <= min(pb) or max(pb) <= min(pa): return False
    return True

def sobrepoe(a, b):
    if a[0] == "poly" or b[0] == "poly": return _sat(pts(a), pts(b))
    A = (a[1]-a[3]/2, a[2]-a[4]/2, a[1]+a[3]/2, a[2]+a[4]/2)
    B = (b[1]-b[3]/2, b[2]-b[4]/2, b[1]+b[3]/2, b[2]+b[4]/2)
    return not (A[2] <= B[0] or B[2] <= A[0] or A[3] <= B[1] or B[3] <= A[1])

# Camadas: XIA = traseira; BAT = média; ALL = ocupa várias camadas (checa contra tudo)
def itens(y_bat):
    return {
      "bateria 603040 (+0,5 inchaço)": ("BAT", rect(0, y_bat, 31.0, 41.0), "vendedor 40×30×6,0; medir"),
      "XIAO ESP32S3 21×17,8": ("XIA", rect(-15.2, 0, 21.0, 17.8), "datasheet p.72"),
      "amp MAX98357A Adafruit 19,4×17,8×3,0": ("XIA", rect(6.1, 0, 19.4, 17.8), "Adafruit #3006"),
      "speaker SP-1511S-2 15×11×2,85 (som p/ direita)": ("ALL", rect(24.5, 0, 2.85, 15.0), "DigiKey/Soberton"),
      "mic Adafruit ICS-43434 16,5×12,7 (em pé)": ("ALL", rect(-5.75, 22.3, 16.51, 2.6), "Adafruit .brd; esp. TBD"),
      "botão PTT B3F-1000 6×6×4,3": ("ALL", rect(19.05, 14.0, 4.3, 6.0), "Omron B3F"),
      "botão Mute B3F-1000 6×6×4,3": ("ALL", rect(19.05, -14.0, 4.3, 6.0), "Omron B3F"),
    }

def antena_dmin(R, bat):
    half = 37.4/2/R; dmin = 1e9
    for k in range(-20, 21):
        a = math.pi + half*k/20; x, y = R*math.sin(a), R*math.cos(a)
        bx = max(abs(x)-bat[3]/2, 0); by = max(abs(y-bat[2])-bat[4]/2, 0)
        dmin = min(dmin, math.hypot(bx, by))
    return dmin

def verifica(chave):
    o = OPCOES[chave]; R = o["R"]; ok_geral = True
    print(f"\n=== {o['nome']}  (Ø int {2*R:.1f}, altura int {o['Hin']:.1f}, td {o['td']}) ===")
    it = itens(o["y_bat"])
    for nome, (cam, s, fonte) in it.items():
        f = folga_parede(s, R); ok = f >= FOLGA; ok_geral &= ok
        print(f"  {'OK   ' if ok else 'FALHA'} folga à parede {f:5.2f}  {nome} [{fonte}]")
    n = list(it.items())
    for i in range(len(n)):
        for j in range(i+1, len(n)):
            (n1, (c1, s1, _)), (n2, (c2, s2, _)) = n[i], n[j]
            if (c1 == c2 or "ALL" in (c1, c2)) and sobrepoe(s1, s2):
                print(f"  FALHA sobreposição: {n1} x {n2}"); ok_geral = False
    bat = it["bateria 603040 (+0,5 inchaço)"][1]
    ok = o["Hin"] >= 17.5; ok_geral &= ok
    print(f"  {'OK   ' if ok else 'FALHA'} antena FPC (17,5 de largura) na parede: altura int {o['Hin']:.1f}; "
          f"distância antena–bateria no plano {antena_dmin(R, bat):.1f} mm (limite de RF: teste do usuário)")
    ok = o["Hin"] >= 12.7 + 2*FOLGA; ok_geral &= ok
    print(f"  {'OK   ' if ok else 'FALHA'} altura do mic em pé 12,7 + folgas ≤ {o['Hin']:.1f}")
    tot = 4*FOLGA + 5.0 + 6.5 + o["td"]; sobra = o["Hin"]-tot
    print(f"  {'OK   ' if sobra >= 0 else 'FALHA'} pilha {tot:.1f} (4 folgas 2,0 + XIAO 5,0 + bat 6,5 + tela {o['td']}) de {o['Hin']:.1f} -> sobra {sobra:.2f}")
    ok_geral &= sobra >= 0
    return ok_geral, it, o

CORES = {"BAT": "#f2c14e", "XIA": "#4fb0c6", "ALL": "#e07a5f"}

def svg_topo(it, o, path, ang_antena=180, alca_ang=None):
    R = o["R"]; s = 8; W = int(2*R*s+90)
    L = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}" viewBox="{-W/2} {-W/2} {W} {W}" font-family="sans-serif" font-size="9">',
         f'<rect x="{-W/2}" y="{-W/2}" width="{W}" height="{W}" fill="white"/>',
         f'<circle r="{R*s}" fill="#f6f6f6" stroke="#333" stroke-width="2"/>',
         f'<circle r="{(R+o["w"])*s}" fill="none" stroke="#999" stroke-dasharray="6 4"/>']
    half = 37.4/2/R
    c0 = math.radians(ang_antena)
    pp = [(R*math.sin(c0+half*k/20)*s, -R*math.cos(c0+half*k/20)*s) for k in range(-20, 21)]
    L.append('<polyline points="%s" fill="none" stroke="#d62828" stroke-width="7"/>' % " ".join(f"{x:.1f},{y:.1f}" for x, y in pp))
    L.append(f'<text x="{(R*math.sin(c0))*s-150:.0f}" y="{-(R*math.cos(c0))*s+(-14 if ang_antena==180 else 0)+(14 if ang_antena==180 else 0):.0f}" fill="#d62828">antena FPC 37,4×17,5 (a testar)</text>')
    for nome, (cam, sh, _) in sorted(it.items(), key=lambda kv: kv[1][0] != "BAT"):
        _, cx, cy, w, h = sh
        L.append(f'<rect x="{(cx-w/2)*s:.1f}" y="{-(cy+h/2)*s:.1f}" width="{w*s:.1f}" height="{h*s:.1f}" fill="{CORES[cam]}" fill-opacity="0.55" stroke="#222"/>')
        L.append(f'<text x="{(cx-w/2)*s+3:.1f}" y="{-cy*s+3:.1f}">{" ".join(nome.split(" ")[:2])[:16]}</text>')
    L.append(f'<rect x="{-R*s-6}" y="{-5.5*s}" width="14" height="{11*s}" fill="#222" fill-opacity="0.25"/>')
    L.append(f'<text x="{-R*s+10}" y="{-5.5*s-6}">USB-C 11×8</text>')
    for yb in (5.84, -5.84):
        L.append(f'<circle cx="{-24.05*s:.1f}" cy="{-yb*s:.1f}" r="{1.75*s:.1f}" fill="none" stroke="#222" stroke-dasharray="3 2"/>')
    ax, ay = ((9, 26.5) if alca_ang is None else (27*math.sin(math.radians(alca_ang)), 27*math.cos(math.radians(alca_ang))))
    L.append(f'<circle cx="{ax*s:.1f}" cy="{-ay*s:.1f}" r="{1.75*s:.1f}" fill="white" stroke="#222"/><text x="{ax*s+16:.1f}" y="{-ay*s+4:.1f}">alça Ø3,5</text>')
    L.append(f'<text x="{-W/2+8}" y="{-W/2+16}" font-size="12">{o["nome"]} — vista da tela (8 px/mm)</text></svg>')
    open(path, "w", encoding="utf-8").write("\n".join(L))

if __name__ == "__main__":
    for ch in ("M", "R"):
        ok, it, o = verifica(ch)
        print("  >>> RESULTADO:", "FECHA" if ok else "NÃO FECHA")
        svg_topo(it, o, f"topo_{ch}.svg")


def antena_alternativas(chave="R", passo=15):
    """Varre a posição angular do arco da antena (0° = topo, sentido horário)
    e mede, no plano, a distância ao componente mais próximo e à bateria.
    Folga de 1,0 mm do arco (corda interna R-1,5) para cada componente."""
    o = OPCOES[chave]; R = o["R"]; it = itens(o["y_bat"])
    half = 37.4/2/R; res = []
    for ang in range(0, 360, passo):
        c = math.radians(ang); dmin_bat = dmin_any = 1e9; quem = ""
        for k in range(-20, 21):
            a = c + half*k/20; x, y = (R-1.0)*math.sin(a), (R-1.0)*math.cos(a)
            for nome, (cam, s, _) in it.items():
                _, cx, cy, w, h = s
                d = math.hypot(max(abs(x-cx)-w/2, 0), max(abs(y-cy)-h/2, 0))
                if d < dmin_any: dmin_any, quem = d, nome.split(" ")[0]
                if nome.startswith("bateria") and d < dmin_bat: dmin_bat = d
        res.append((ang, dmin_bat, dmin_any, quem))
    return res

if __name__ == "__main__":
    print("\nPosições alternativas da antena (opção R; 0°=topo, horário):")
    for ang, db, da, q in antena_alternativas():
        print(f"  {ang:3d}°  bateria {db:5.1f} mm  | qualquer peça {da:5.1f} mm ({q})")


def itens_v03():
    """Layout v0.3: antena na parede direita (90°); speaker no topo (som p/ cima);
    mic em flex (cabeça ~6,2 × 3,5, AN-000088) na parede inferior; PTT no topo; Mute embaixo."""
    return {
      "bateria 603040": ("BAT", rect(0, 0, 31.0, 41.0), "varejo"),
      "XIAO": ("XIA", rect(-15.2, 0, 21.0, 17.8), "datasheet p.72"),
      "amp": ("XIA", rect(6.1, 0, 19.4, 17.8), "Adafruit"),
      "speaker SP-1511S-2 (som p/ cima)": ("ALL", rect(5.0, 22.8, 15.0, 2.85), "DigiKey"),
      "mic flex EV_ICS-43434-FX": ("ALL", rect(2.0, -26.3, 6.2, 1.3), "TDK AN-000088"),
      "Mute B3F": ("ALL", rect(-6.5, -23.3, 6.0, 4.3), "Omron"),
      "PTT B3F": ("ALL", rect(-7.0, 23.2, 6.0, 4.3), "Omron"),
    }

def verifica_v03():
    R = OPCOES["R"]["R"]; it = itens_v03(); ok = True
    print("\n=== v0.3 (antena na direita) ===")
    for n, (c, s, f) in it.items():
        g = folga_parede(s, R); ok &= g >= FOLGA
        print(f"  {'OK   ' if g >= FOLGA else 'FALHA'} folga à parede {g:5.2f}  {n} [{f}]")
    nm = list(it.items())
    for i in range(len(nm)):
        for j in range(i+1, len(nm)):
            (a, (c1, s1, _)), (b, (c2, s2, _)) = nm[i], nm[j]
            if (c1 == c2 or "ALL" in (c1, c2)) and sobrepoe(s1, s2):
                print("  FALHA sobreposição:", a, "x", b); ok = False
    half = 37.4/2/R; dm = 1e9
    for k in range(-20, 21):
        a = math.pi/2 + half*k/20; x, y = (R-1)*math.sin(a), (R-1)*math.cos(a)
        _, cx, cy, w, h = it["bateria 603040"][1]
        dm = min(dm, math.hypot(max(abs(x-cx)-w/2, 0), max(abs(y-cy)-h/2, 0)))
    print(f"  antena (direita) -> bateria {dm:.1f} mm (RF a testar)")
    print("  >>> RESULTADO v0.3:", "FECHA" if ok else "NÃO FECHA")

if __name__ == "__main__":
    verifica_v03()
    svg_topo(itens_v03(), OPCOES["R"], "topo_v03.svg", ang_antena=90, alca_ang=155)


# ---------------------------------------------------------------------------
# v0.4: placa integrada Waveshare ESP32-S3-LCD-1.28 (substitui XIAO + módulo de tela)
# Camadas em Z (trás -> frente): tampa | folga | amp (TRAS) | folga | bateria (BAT) | folga | placa+tela (FRENTE) | folga | frente
# Placa: R = 18,25 (Ø36,5); USB-C de 12,81 de largura sai ~3,0 mm além do círculo (lido do desenho da wiki).
# Orientação: USB-C para a esquerda; antena cerâmica SUPOSTA na borda oposta (direita) -> hipótese a testar.
# ---------------------------------------------------------------------------
R_PLACA = 18.25
USB_SAIDA = 15.77 + 5.48 - R_PLACA   # ≈ 3,0 mm além do círculo (corda 18,37 a y≈15,77 + 5,48)

def itens_v04():
    return {
      "bateria 603040": ("BAT", rect(-2.0, 0, 31.0, 41.0), "varejo"),
      "amp MAX98357A": ("TRAS", rect(0, 0, 19.4, 17.8), "Adafruit"),
      "USB-C da placa (parte que excede o círculo)": ("FRENTE", rect(-(R_PLACA+USB_SAIDA/2-0.0), 0, USB_SAIDA+0.0, 12.81), "wiki Waveshare"),
      "speaker SP-1511S-2 (som p/ cima)": ("ALL", rect(0.0, 23.75, 15.0, 2.85), "DigiKey"),
      "mic flex EV_ICS-43434-FX": ("ALL", rectp(-120.0, 26.0, 6.2, 1.3), "TDK AN-000088"),
      "Mute B3F": ("ALL", rectp(-63.0, 24.5, 6.0, 4.3), "Omron"),
      "PTT B3F": ("ALL", rectp(55.0, 24.5, 6.0, 4.3), "Omron"),
    }

def verifica_v04(T=None):
    o = OPCOES["R"]; R = o["R"]; it = itens_v04(); ok = True
    print("\n=== v0.4 (placa Waveshare ESP32-S3-LCD-1.28) ===")
    for n, (c, s, f) in it.items():
        g = folga_parede(s, R); ok &= g >= FOLGA
        print(f"  {'OK   ' if g >= FOLGA else 'FALHA'} folga à parede {g:5.2f}  {n} [{f}]")
    g = R - R_PLACA; print(f"  OK    placa Ø36,5: folga radial à parede {g:.2f}")
    nm = list(it.items())
    for i in range(len(nm)):
        for j in range(i+1, len(nm)):
            (a, (c1, s1, _)), (b, (c2, s2, _)) = nm[i], nm[j]
            if (c1 == c2 or "ALL" in (c1, c2)) and sobrepoe(s1, s2):
                print("  FALHA sobreposição:", a, "x", b); ok = False
    # itens ALL contra o círculo da placa (camada FRENTE)
    for n, (c, s, _) in it.items():
        if c == "ALL":
            if s[0] == "poly":
                P = s[5]; d = min(math.hypot(P[i][0]+(P[(i+1)%4][0]-P[i][0])*t/10, P[i][1]+(P[(i+1)%4][1]-P[i][1])*t/10) for i in range(4) for t in range(11)) - R_PLACA
            else:
                _, cx, cy, w, h = s
                d = math.hypot(max(abs(cx)-w/2, 0), max(abs(cy)-h/2, 0)) - R_PLACA
            if d < FOLGA: print(f"  FALHA {n} a {d:.2f} mm do círculo da placa"); ok = False
    bat = it["bateria 603040"][1]
    dant = (R_PLACA) - (bat[1] + bat[3]/2)
    print(f"  antena cerâmica (suposta na borda direita): {dant:.1f} mm da borda da bateria no plano (z separado; RF a testar)")
    tmax = o["Hin"] - 3.0 - 6.5 - 4*FOLGA
    print(f"  espessura máxima da placa+tela (com o amp atrás da bateria): {tmax:.1f} mm (valor real: não encontrado)")
    print("  >>> RESULTADO v0.4:", "FECHA (sujeito à espessura)" if ok else "NÃO FECHA")
    return ok

if __name__ == "__main__":
    verifica_v04()
