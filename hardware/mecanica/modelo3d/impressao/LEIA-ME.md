# Dock DeskMind — arquivos para impressão 3D

Gerados por `../cad_dock_v05.py` (CadQuery) em 2026-12-14. **Nada foi impresso nem fatiado**: tudo abaixo é geometria
verificada no CAD (sem interferência nas poses aberta e fechada, malhas fechadas) e **sugestões não testadas**.

## Peças a imprimir

| Arquivo | Qtd | Tamanho (mm) | Volume | Orientação |
|---|---|---|---|---|
| `dock_base.stl` | 1 | 65 × 68 × 14,6 | 31,7 cm³ | como está (face de baixo na mesa) |
| `dock_escora.stl` | 1 | 10 × 35,9 × 4 | 1,3 cm³ | como está (deitada) |
| `puck_corpo.stl` | 1 | 60 × 63,6 × 22 | 11,3 cm³ | frente (janela da tela) na mesa; abertura para cima |
| `puck_tampa.stl` | 1 | 59,5 × 60 × 7,8 | 4,3 cm³ | face traseira e aba da escora para cima; lábio para baixo |

Dock: sem suportes previstos (canal e rebaixo abertos para cima, orelhas até a mesa). Furos dos pinos horizontais (Ø2,2),
podem sair levemente ovais.

**Puck (precisa de suporte, só em dois pontos):**
- `puck_corpo`: as duas abas redondas da dobradiça saem da parede para fora do círculo e, com a frente na mesa, ficam no ar:
  suporte só sob elas (de preferência árvore), com os furos Ø2,2 para cima.
- `puck_tampa`: o disco fica sobre o lábio de 1 mm; suporte curto sob o disco ou *brim*.
- Parafusos M2×4 (4), insertos de latão M2 (Ø3,6 × 3,0) e o resto da eletrônica **não** se imprimem.
- `puck_anel` só existe se `T` > 7,5 (ainda não é o caso).

## Peças que **não** se imprimem (comprar ou cortar)

| Peça | Qtd | Medida | Para quê |
|---|---|---|---|
| Haste de 2 mm (aço, latão ou fibra de carbono) | 2 | ≈ 10,3 mm cada | pinos da dobradiça (orelha da base e aba do puck) |
| Haste de 2 mm | 1 | ≈ 9,6 mm | pino da escora na aba do puck |

Filamento de 1,75 mm **não serve**: sobra 0,45 mm de folga no furo de 2,2. As hastes precisam ser de 2 mm; confirmar o
diâmetro real com paquímetro antes de cortar.

## Sugestões (não testadas)

- PETG ou PLA, camada de 0,2 mm, 4 paredes, preenchimento de 25–30 %.
- **Imprima a escora primeiro** (1,3 cm³, rápida) e teste o furo com a haste: se apertar, aumente o furo no CAD (`HOLE`)
  em vez de furar na mão. Só depois imprima a base.
- Cuidado com o "pé de elefante" na primeira camada: o piso do rebaixo tem 1,2 mm e o canal tem folga de 0,3 mm.
- Largura de linha de 0,4 mm; paredes finas do projeto: garfo da escora 2,3 mm, orelhas 6 mm, piso do canal 2,5 mm.

## O puck e a espessura `T`

Os STL do puck valem para `T` = 7,5 mm (padrão assumido, **não medido**; ver `PARAMETROS-CARCACA.md` §6). Se a placa for mais grossa,
rode `python ../cad_dock_v05.py 67.5 20 35 T A` para regerar tudo; se `T` > 7,5 sai também `puck_anel.stl`.
Imprimir o puck antes de saber `T` arrisca refazer.

## Limites conhecidos

- A trava da posição aberta é um rebaixo de 1,3 mm no piso; para fechar é preciso levantar um pouco o puck. **Não validado**.
- Pino do puck e orelhas sem folga de impressão além do furo maior; não testado com a sua impressora.
- Tamanho da mesa da impressora **não informado**; a base (65 × 68) cabe em mesas de 100 mm ou mais.
- Estabilidade com o peso real do puck: só geometria (centro de massa sobre a base), sem massas medidas.

## Pino dos botões (peça nova)

`botao_pino_x2.stl`: 2 pinos (PTT e Mute) Ø2,8 com flange Ø4,4, para o dedo alcançar o êmbolo do B3F através do furo Ø3,5
(sem eles o êmbolo fica a 3,35 mm da face externa). Imprimir em pé (flange para baixo). Curso e força **não validados**.

## Variante para placa mais grossa

`../impressao_T9.5/` traz o puck para T = 9,5 mm (corpo de 24 mm + `puck_anel.stl` de 2 mm, parafusos M2×6). Base e escora são as mesmas das duas pastas.
