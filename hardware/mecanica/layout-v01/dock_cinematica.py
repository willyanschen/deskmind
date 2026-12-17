"""Cinemática do dock (PROPOSTA): puck articulado na borda frontal da base + escora com pé em fenda.

Plano lateral (X para trás, sobre a base; Y para cima). Dobradiça na borda frontal da base (origem).
Puck: diâmetro D; direção do puck a partir da dobradiça faz ângulo theta com a base (theta = 'inclinação'
de docs/01, 65–70°, estimativa do JPEG). Escora de comprimento L, articulada no puck a 'a' mm da dobradiça
(ao longo do puck) e com o pé deslizando na base a 'b' mm da dobradiça.
Aberto:  L² = a² + b² − 2·a·b·cos(theta).   Fechado (theta=0, puck deitado): pé em b_f = a + L.
"""
import math

DZ_PE = 2.5   # pé no canal da base, abaixo da superfície (escora de 3 mm em canal de 4 mm)

def escora(a, b_aberto, theta_deg):
    th = math.radians(theta_deg)
    return math.hypot(b_aberto - a*math.cos(th), a*math.sin(th) + DZ_PE)

def analisa(a, b_aberto, theta, D=60.0, esp_puck=22.0, base_prof=65.0, base_esp=8.0, margem_fim=7.0):
    L = escora(a, b_aberto, theta); b_fechado = a + L
    th = math.radians(theta)
    return dict(theta=theta, a=a, b_aberto=b_aberto, L=L, b_fechado=b_fechado,
                curso_fenda=b_fechado - b_aberto,
                cabe_na_base=b_fechado <= base_prof - margem_fim,
                altura_topo=D*math.sin(th), avanço_topo=D*math.cos(th),
                pilha_fechada=base_esp + esp_puck,
                cg_atras_da_dobradica=(D/2)*math.cos(th))

if __name__ == "__main__":
    print("a  b_ab  theta |  L    b_fech  curso  cabe  | altura topo | pilha fechada")
    for theta in (65, 67.5, 70):
        for a, b in ((20, 35), (20, 30), (25, 40)):
            r = analisa(a, b, theta)
            print(f"{a:2d} {b:3d}  {theta:5.1f} | {r['L']:5.1f} {r['b_fechado']:6.1f} {r['curso_fenda']:6.1f} "
                  f"{'sim' if r['cabe_na_base'] else 'NÃO'}   | {r['altura_topo']:5.1f}       | {r['pilha_fechada']:.0f}")
