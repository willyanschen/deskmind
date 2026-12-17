---
title: "DeskMind — Parâmetros da carcaça (v0.4)"
aliases:
  - Parâmetros da carcaça
tags:
  - deskmind
  - hardware
  - mecanica
  - carcaca
projeto: DeskMind
status: pronto para modelar, com `T` em aberto
atualizado: 2026-12-14
---

# DeskMind — Parâmetros da carcaça (layout v0.4)

Tabela única para o modelo 3D. Origem de cada valor: `layout-v01/layout_v01.py` (`verifica_v04()`),
[[DIMENSOES]] e [[PROJETO-CARCACA]]. Unidades em mm. **Nada aqui foi modelado nem impresso.**
Convenção: X à direita de quem olha a tela, Y para cima (puck em pé), Z da face traseira (0) para a tela.
Ângulos na parede: 0° = topo, sentido horário (90° = direita, 270° = esquerda).

## 1. Parâmetros fechados

| Parâmetro | Valor | Origem |
|---|---|---|
| Diâmetro externo `D` | 60,0 | aprovado (D6) |
| Parede lateral | 2,0 | aprovado |
| Tampas (traseira e frente) | 1,5 cada | aprovado |
| Diâmetro interno | 56,0 | calculado |
| Altura externa base `H` | 22,0 (+ anel `A`, 0 a 4) | §3.4 do projeto |
| Janela da tela (Ø visível) | **Ø32,4** ativo; abertura sugerida Ø33,4 com chanfro de 0,5 | wiki Waveshare; abertura é escolha de projeto |
| Placa Waveshare | Ø36,5, centrada em (0, 0), camada da frente | wiki Waveshare |
| USB-C | à esquerda (270°), y = 0; abertura de **13,8 de largura** (conector 12,81 + 1,0); altura em Z: `TBD` (depende de `T`) | wiki Waveshare; altura `TBD` |
| Bateria 603040 | centro (−2,0; 0), 31 × 41 (inchaço 0,5 incluído), camada do meio | varejo |
| Amp (breakout Adafruit) | centro (0, 0), 19,4 × 17,8 × 3,0, camada traseira | Adafruit |
| Speaker SP-1511S-2 | centro (0,0; 23,75), som para cima, grelha na parede superior; 15 × 2,85 no plano | DigiKey |
| PTT (B3F-1000) | parede direita alta: 55° (horário do topo), raio do centro 24,5, 6,0 × 4,3, apontando para fora | Omron |
| Mute (B3F-1000) | parede esquerda alta: −63°, raio 24,5, 6,0 × 4,3, apontando para fora | Omron |
| Mic em flex | cabeça a −120° (esquerda, abaixo do meio), raio 26,0, 6,2 × 1,3 deitada na parede; furo de som Ø1,0 a 1,5 | TDK AN-000088 |
| Parafusos da tampa | 4 × **M2 × 4** (com anel A: 4 + A, usar 6 ou 8), cabeça Ø3,8 × 1,2 rebaixada na tampa; insertos Ø3,6 × 3,0 (furo Ø3,2 com 4,5 de profundidade), bossas Ø5,5 em r = 27,0 nos ângulos **40°, 130°, 195° e 335°** | folgas ≥ 0,5 mm a todas as peças (script) |
| Alça | furo Ø3,5 a 160° (parte de baixo à direita) | folga a componentes ≥ 0,5 mm (script) |
| Lábio/encaixe da tampa | 1,0 de altura, 0,15 de folga radial, com entalhes nas bossas; sem cola. Entalhes de alavanca: **não modelados** | projeto |

Folgas à parede (blockout v0.5): bateria 1,05 · speaker 1,73 · PTT 1,18 · Mute 1,18 · mic 1,17 · USB-C 5,81.

## 2. Parâmetros em aberto (dependem de peça ou de teste)

| Parâmetro | Situação | Quem resolve |
|---|---|---|
| `T`: espessura da placa com a tela | limite 7,5 (H = 22); `A = T − 7,5` arredondado para 0, 2 ou 4 | resposta da Waveshare ou medir ao chegar |
| Posição da antena cerâmica da placa | suposta na borda oposta ao USB-C | teste de RF (usuário) |
| Altura z da abertura USB-C | `TBD` | `T` e desenho da placa |
| Espessura do mic em flex com chip | ~1,3 (estimada) | medir |
| Pino 1 do MX1.25 / R3 (ISET) | perguntado ao fornecedor | Waveshare |
| Cinemática do dock | no papel (`PROJETO-CARCACA.md` §6) | mockup de cartolina |
| BOOT/RESET | sem furo na tampa (sob a bateria) | gravar pela USB ou abrir a tampa |

## 3. Anel espaçador (variável)

Anel de mesma seção da parede (Ø60 externo, Ø56 interno, borda de 1,0 de lábio dos dois lados),
altura `A` = 0, 2 ou 4. Imprimir só depois de medir `T`. O dock e a janela não mudam.

## 4. Como conferir

```powershell
cd hardware\mecanica\layout-v01
python layout_v01.py     # imprime as verificações v0.2/v0.3/v0.4 e gera os SVGs
python dock_cinematica.py
```

As bossas e a alça foram escolhidas pelo varredor de ângulos (r = 27, Ø5,5, folga ≥ 0,5); se o
layout mudar, repetir a varredura. Na v0.5 (botões e mic nas laterais) as bossas ficam em **40°, 130°, 195° e 335°**: a checagem no CAD mostrou que as de 55°, 245° e 305° colidiam com o PTT, o mic e o Mute.

## 5. Blockout gerado (2026-12-14)

`modelo3d/blockout_v04.py` (Blender 5.3, `blender -b --python blockout_v04.py -- T A`) gera
`deskmind_blockout.blend`, `.stl`, `relatorio-encaixe.md/.json` e `render-topo.png` com régua de 50 mm. (`render-topo.png` apagado em 2026-12-16: era um círculo cinza de teste; regenerável pelo `blockout_v04.py`.)
Resultado com T = 7,5 e anel 0: **blockout aprovado** (folgas à parede ≥ 0,57; sem interseção; folga tela→frente 0,5).
Com T = 9,0 e anel 0 o relatório **reprova** (−1,0 mm): é o caso do anel espaçador. **Não atende** o
critério final do briefing (folga ≥ 1 mm em cota estimada): **atendido** na v0.5 (botões e mic nas paredes laterais altas).
O STEP não é gerado (o Blender não exporta STEP); abertura USB-C com altura 4,5 e z centrado na placa são **TBD**.

## 6. Configuração padrão até chegarem os dados (2026-12-14)

Valores assumidos para seguir; **trocar quando a Waveshare responder ou a placa chegar**:

| Parâmetro | Padrão assumido | Por quê | Troca |
|---|---|---|---|
| `T` (placa + tela) | **7,5 mm** | maior valor que cabe no Ø60×22 com anel 0; **não é medida** | `blockout_v04.py -- T A` |
| Anel espaçador `A` | **0** | decorre de `T` ≤ 7,5 | A = 2 se `T` ≤ 9,5; A = 4 se `T` ≤ 11,5 |
| Parafuso M2 | **×4** | 4 + A | 6 com A = 2; 8 com A = 4 |
| Antena cerâmica | borda direita (90°) | hipótese | teste de RF (`roteiro-teste-placa-rf.md`) |
| USB-C | 13,8 × 4,5, centro de `T` | estimativa | medir na placa |
| Posições | layout v0.5 (§ acima) | busca de folgas | só muda se a antena/RF pedir |

Se `T` > 7,5, o blockout reprova (testado com T = 9,0, A = 0: −1,0 mm) e o anel resolve até `T` = 11,5.

## 7. Modelo sólido e STEP (2026-12-14)

`modelo3d/cad_v05.py` (CadQuery) gera `deskmind_puck.step` (corpo, tampa, anel se A > 0, 4 parafusos e 8 envelopes de componentes) e
`relatorio-cad.json` (interseções envelope × casca). O dock está em `cad_dock_v05.py` (`deskmind_dock_aberto.step`, `deskmind_dock_fechado.step`, `relatorio-dock.json`): base com canal de 12 mm e rebaixo de trava, orelhas, pinos Ø2, escora de 31,9 mm (garfo, furo Ø2,2) e a **carcaça real** do puck (abas da dobradiça fundidas ao corpo), verificados por interferência nas duas poses (zero). Saídas para impressão em `impressao/` (T = 7,5) e `impressao_T9.5/` (T = 9,5, anel 2 mm); montagem no Blender em `montagem_v05.py`. Não fatiado nem impresso; detente da escora e folgas de impressão não validados. A tampa tem **2 entalhes de alavanca** (90° e 270°, 8 mm).
O CAD achou um erro que o Blender não via: as bossas de 55°, 245° e 305° colidiam com o PTT, o mic e o Mute da v0.5;
agora estão em 40°, 130°, 195° e 335° (a ≥ 0,5 mm de todas as peças, longe da abertura do USB-C e da antena suposta).
Os envelopes são caixas: o STEP serve para conferir encaixe, **não** para imprimir como está (sem dobradiça, pino ou detente).

### 6.1 Espessura `T`: estimativa e teto (2026-12-14)

- **Teto de projeto:** `T` = 7,5 mm (a carcaça Ø60×22 foi dimensionada para isso).
- **Estimativa (sem medida, sem fonte direta):** `T` ≈ **5 a 7 mm**; proxy **6,5 mm**. Soma de partes: módulo da mesma tela (≈ 5,1 mm, derivado de pontos do STEP do módulo, não rotulado), mais componentes da face de trás (o mais alto deve ser o MX1.25; o indutor do conversor tem 1,2 mm no esquema).
- **Uso:** só para saber que há ≈ 1 mm de margem na frente. **Não alterar** a carcaça nem o CAD por causa dela: a altura de 22 mm é o teto, e `T` real só vem da medição ou da Waveshare.
- **Premissa que invalida tudo:** a placa **sem os pinos 2×20 de 1,27 mm soldados**. Soldados, eles ficam na face de trás, contra a bateria, e estouram o limite.

