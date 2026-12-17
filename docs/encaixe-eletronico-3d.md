---
title: "DeskMind — Encaixe eletrônico no puck"
aliases:
  - Encaixe eletrônico 3D
tags:
  - deskmind
  - hardware
  - mecanica
  - encaixe
projeto: DeskMind
status: rascunho
atualizado: 2026-12-14
fontes:
  - hardware/mecanica/DIMENSOES.md
  - hardware/DECISOES.md
  - hardware/datasheets/placas/xiao-esp32s3.pdf
---

# DeskMind — Encaixe eletrônico no puck Ø58 × 20 mm

> **Atualização 2026-12-14:** o puck Ø60×22 foi aprovado pelo usuário (D6) e o layout passou
> para a v0.2 (som lateral, cotas de datasheet/STEP/varejo). Onde este texto citar Ø58×20,
> interno 53 mm ou layout v0.1, vale `hardware/mecanica/PROJETO-CARCACA.md` e `DIMENSOES.md`.
> O corpo abaixo é o registro da análise original e não foi reescrito.

Verifica se cada componente cabe no puck conforme as cotas registradas, em **vista de
topo** e em **altura empilhada**. Achados e severidades em [[auditoria-hardware]];
alternativas em [[alternativas-hardware]]. Nenhuma cota vem de escala de JPEG.

## 1. Premissas (D6 e regra D3)

| Parâmetro | Valor | Origem |
|---|---|---|
| Ø externo × espessura | 58 × 20 mm | `[Projeto D6]` |
| Parede | 2,5 mm | `[Projeto D6]` |
| Ø interno (D) | ~53 mm (R = 26,5) | `[Projeto D6]` |
| Altura interna | ~15 mm (20 − 2 × 2,5) | `[Projeto D6]`; o handoff cita "tampas ~2 mm" |
| Folga por lado | 0,5 mm | `[DIMENSOES]` |
| Inchaço da bateria | 0,5 mm | `[DIMENSOES]` |
| Bossas, nervuras, raios | **ignorados** | `[Análise]` — só reduzem o espaço |

Regra de encaixe circular: `√(a² + b²) + 2·folga ≤ D`.

## 2. Vista de topo

### 2.1 Orçamento de área `[Análise]`

| Item | Envelope (mm) | Área (mm²) | Origem da cota |
|---|---|---|---|
| Disco interno Ø53 | — | 2 206 | D6 |
| Bateria 603040 | 30 × 40 | 1 200 (54%) | nominal; medir `[TBD]` |
| XIAO ESP32S3 | 21,0 × 17,8 | 374 | `[Datasheet p.72]` |
| Antena FPC | 37,4 × 17,5 (+ cabo 80) | 655 | `[Datasheet p.78]` |
| Speaker Ø20 | Ø20 | 314 | `[SparkFun, web]` |
| Amp breakout | ~19 × 18 | 342 | docs/01, `[TBD]` |
| **Soma (sem tela)** | | **2 885** | **> 2 206** |
| Tela GC9A01 | Φ37,5 | 1 105 | `[Waveshare, web]` |

A soma excede o disco em 31%, sem a tela. Logo, o conjunto **só fecha empilhando**.

### 2.2 O que sobra ao lado da bateria

Bateria 603040 centrada (a diagonal de 50,0 mm deixa só 1,5 mm de folga por canto, então
não há como deslocá-la):

| Região | Profundidade (mm) | Corda (mm) | Útil (−0,5 de folga) |
|---|---|---|---|
| Lados da largura (|y| > 15) | 11,5 | 43,7 | **11,0** |
| Lados do comprimento (|x| > 20) | 6,5 | 34,8 | **6,0** |

Nenhum componente com lado ≥ 11 mm cabe nesses segmentos: **XIAO (17,8), speaker
(≥ 14), amp (18) e tela não cabem ao lado da bateria**. Os segmentos servem só para o mic
(3,5 × 2,65 mm de componente), passivos, PTC, conector e passagem de fios.

### 2.3 Tabela componente × envelope × colocação × veredito

| Componente | Envelope (mm) | Colocação proposta | Folga / margem | Veredito | Fonte e tipo |
|---|---|---|---|---|---|
| LiPo 603040 | 6 × 30 × 40; diag. 50,0 | Camada traseira, centrada | D3: 51,0 ≤ 53 (2,0); com inchaço 0,5/lado: 52,4 (0,6) | **Ajustado** | DIMENSOES, medido pendente |
| XIAO ESP32S3 | 21,0 × 17,8 × 5,0; +1,8 de USB-C | Camada do meio, USB-C na borda | Corda livre alta | **Cabe** (só empilhada) | Datasheet p.72/77, oficial |
| Antena FPC + cabo | 37,4 × 17,5; R_cabo ≥ 5 | Sem região livre | Regra "longe de bateria/tela" violada | **Não cabe** conforme o datasheet | Datasheet p.78/86, oficial |
| Tela GC9A01 | Φ37,5 (40,4 × 37,5); esp. TBD | Camada frontal | Φ37,5 < 53 | **Cabe** se for esse módulo; **não cabe** se 38 × 45,5 (diag. 59,3) | Secundária; `[TBD]` |
| Speaker Ø20 × 4 ou oval 20 × 14 × 3,5 | ver coluna | Camada do meio, ao lado da XIAO | bbox 41,5 × 20; meia-diag. 23,0 ≤ 26,0 | **Cabe** (sem volume traseiro) | SparkFun/Soberton, web; vol. TBD |
| Amp MAX98357A breakout | ~19 × 18 × TBD | Não há lugar | 2ª fileira: canto 28,3 > 26,0 | **Não cabe** na camada XIAO+speaker | DIMENSOES `[TBD]` |
| Amp CI nu (TQFN 3 × 3 × 0,75) | 3,00 × 3,00 | Em PCB própria | trivial | **Cabe** | Datasheet MAX98357A, oficial |
| Mic ICS-43434 | 3,50 × 2,65 × 0,98 | Segmento ao lado da bateria | trivial | **Cabe** | Datasheet p.1/19, oficial |
| Mic breakout/flex | `TBD` | — | — | Pendente | medir |
| PTC 1 A, conector JST-PH | `TBD` | Segmento do comprimento | 6,0 mm úteis | Pendente | medir |
| USB-C recorte | 11,0 × 8,0 + 15 livres | Borda | — | Pendente (keep-out) | Datasheet p.77 |

## 3. Altura empilhada

Camadas: **L1** tela; **L2** XIAO + speaker (mesma camada, ver 2.3); **L3** bateria.
A tabela usa 3 folgas de 0,5 mm (frente/L1, L1/L2 e L2/L3), com a face traseira da bateria
encostada na tampa; é premissa `[Estimativa]`. Com uma 4ª folga (L3/tampa) a pilha cresce
0,5 mm.

| Camada | Altura (mm) | Origem |
|---|---|---|
| L1 tela | `td` (TBD) | medir o módulo |
| L2 XIAO (5,0) ⊇ speaker (4,0 ou 3,5) | 5,0 | Datasheet p.72; web |
| L3 bateria 6,0 + inchaço 0,5 | 6,5 | DIMENSOES |
| Folgas (3 × 0,5) | 1,5 | DIMENSOES |
| **Total** | **`td` + 13,0** | |

| `td` (mm) | Pilha | Folga p/ 15 mm |
|---|---|---|
| 1,5 | 14,5 | 0,5 |
| 2,0 | 15,0 | 0,0 |
| 2,5 (estimativa histórica) | 15,5 | −0,5 → **não cabe** |
| 3,0 | 16,0 | −1,0 |

Veredito: **ajustado ou não cabe**, conforme `td`. Não inclui amp em PCB própria,
PTC/conector, espuma, fios nem volume acústico do speaker. A conta de 11,6 mm do
handoff usa "PCB 1,6 mm" e ignora o speaker; com a XIAO de 5,0 mm ela dá 15,0 mm.

## 4. Checklist de keep-outs

| Keep-out | Valor | Fonte | Estado |
|---|---|---|---|
| Abertura USB-C | 11,0 × 8,0 mm | Datasheet p.77 | `[ ]` registrar |
| Plugue USB-C | 15,0 mm livres à frente | Datasheet p.77 | `[ ]` Conflita com o dock? |
| Protrusão do conector | 1,80 mm | Datasheet p.77 | `[ ]` |
| BOOT/RESET acessíveis | posição no datasheet p.78 | Datasheet | `[ ]` |
| Antena FPC | 37,4 × 17,5; sem metal/bateria/tela | Datasheet p.78/86 | `[ ]` **bloqueador** |
| Cabo U.FL | R ≥ 5 mm; sem esforço | Datasheet p.79 | `[ ]` |
| Pads BAT± | 2,03 × 1,02; centros p.80 | Datasheet p.80 | `[ ]` |
| Furo do mic | ≥ 0,5 mm (ICS-43434) | DIMENSOES | `[ ]` |
| Volume traseiro do speaker | `TBD` | — | `[ ]` |
| SoC sem tela/bateria direto em cima | verificação térmica | Datasheet p.89 | `[ ]` |
| Raio de dobra de fios | ≥ 3 × diâmetro | DIMENSOES | `[ ]` |
| Bossas M2/M2,5 | reduzem o disco | D6 | `[ ]` |

## 5. Cotas `TBD` a medir (ordem de impacto)

1. **Espessura `td` do módulo GC9A01** e seu contorno real (Φ37,5? 38 × 45,5?).
2. **603040 real**: espessura, largura, comprimento, inchaço e posição dos fios/PCM.
3. **Speaker escolhido**: diâmetro, altura, volume traseiro; hoje só a faixa 20–36 mm.
4. **Posição, material e raio da antena FPC** no puck; teste de RF.
5. Amp: breakout (comprimento × largura × altura) ou PCB própria.
6. Mic: breakout/flex e posição do furo de som.
7. PTC, conector JST-PH, P-MOSFET de proteção e o chicote da bateria.
8. USB-C: recorte e dock (15 mm de plugue × altura do dock).
9. XIAO real com ou sem headers (altura sobe com pinos).

## 6. Conclusão

Como especificado, o puck Ø58 × 20 **não fecha com folga**: a 603040 passa por 2,0 mm
(0,6 mm com inchaço); o resto só cabe empilhado; a antena exigida pelo datasheet não
tem posição válida; e a pilha só alcança 15 mm se a tela tiver ≤ 2,0 mm. Faça o mockup
de papelão (gate D6) já com antena, speaker e tela reais antes de qualquer malha.
