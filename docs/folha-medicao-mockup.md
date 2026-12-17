---
title: "DeskMind — Folha de medição e mockup"
aliases:
  - Folha de medição
tags:
  - deskmind
  - hardware
  - mecanica
  - mockup
projeto: DeskMind
status: rascunho
atualizado: 2026-12-14
fontes:
  - docs/encaixe-eletronico-3d.md
  - hardware/mecanica/DIMENSOES.md
---

# DeskMind — Folha de medição e mockup (gate D6, reescrita para a v0.4)

> **Reescrita em 2026-12-14.** A versão anterior media a XIAO e o módulo GC9A01 em um puck Ø58×20; foi trocada
> pela Waveshare ESP32-S3-LCD-1.28 e pelo puck Ø60×22 (interno Ø56 × 19). Cotas vigentes: [[DIMENSOES]] e
> [[PARAMETROS-CARCACA]]. O teste de RF fica em [[roteiro-teste-placa-rf]].

Preencha com paquímetro e registre cada valor em [[DIMENSOES]] como `medido` (data e instrumento).
Folga 0,5 mm por lado; inchaço da bateria 0,5 mm.

**Data:** ____/____/______  **Instrumento:** ______________  **Resolução:** ______ mm

## 1. Medidas (só o que decide o encaixe)

### 1.1 Placa Waveshare ESP32-S3-LCD-1.28 (decide `T` e o anel espaçador)
| Item | Medido (mm) | Critério |
|---|---|---|
| **Espessura total `T`** (placa + tela + componentes, sem headers) | ______ | ≤ 7,5 → anel 0; ≤ 9,5 → 2; ≤ 11,5 → 4; acima: rever |
| Mesma, com headers soldados | ______ | anotar |
| Diâmetro | ______ | 36,5 (wiki) |
| Saliência do USB-C além do círculo | ______ | ≈ 3,0 |
| Largura do conector USB-C | ______ | 12,81 |
| Altura do conector e posição em Z | ______ | `TBD` (usa 4,5 mm como estimativa) |
| Posição da antena cerâmica | ______ | suposta oposta ao USB-C |
| Pino 1 do MX1.25 (VBAT?) | ______ | esquema: P1 pino 1 = VBAT |

### 1.2 LiPo 603040
| Item | Medido (mm) | Critério |
|---|---|---|
| Espessura (a) | ______ | ≤ 6,0 (+0,5 de inchaço = 6,5) |
| Largura (b) × comprimento (c) | ______ | 30 × 40 nominais; 31 × 41 com inchaço |
| Saída dos fios (lado, comprimento), conector e PCM | ______ | conector deve ser MX1.25 com a polaridade certa |
| Capacidade impressa | ______ | 800 mAh esperado |

### 1.3 Speaker SP-1511S-2, amp, mic e botões
| Item | Medido (mm) | Critério |
|---|---|---|
| Speaker | ______ | 15 × 11 × 2,85 (varejo) |
| Breakout MAX98357A | ______ | 19,4 × 17,8 × 3,0 (Adafruit) |
| Flex ICS-43434: cabeça, espessura | ______ | ≈ 6,2 × 3,5; espessura estimada 1,3 |
| Botão B3F-1000 | ______ | 6 × 6 × 4,3 |

## 2. Mockup de cartolina (gabaritos 1:1)
1. Imprimir `hardware/mecanica/mockup/gabarito-puck-A4.svg` a 100% (régua de 50 mm) e montar o cilindro **Ø60 externo, Ø56 interno, 22 mm**.
2. Recorte do USB-C de **13,8 mm** de largura na parede esquerda.
3. Recortar as peças pelos gabaritos (ou blocos de papelão com as cotas **medidas**) e montar em camadas, da traseira à frente:
   amp, bateria, placa+tela (espessura `T`), 0,5 mm de folga entre elas.

| Verificação | Resultado | Aprovado se |
|---|---|---|
| Pilha fechada | ______ mm | ≤ 22 (+ anel A) |
| Bateria entra e sai sem compressão | S / N | folga ≥ 0,5 mm |
| Speaker, mic, PTT e Mute cabem na parede | S / N | folga ≥ 0,5 mm (≥ 1,0 desejável) |
| PTT apertável sem tapar a grelha do speaker | S / N | sim |
| Plugue USB-C encaixa com a peça no lugar | S / N | sem interferência |
| Antena fora da bateria e longe de metal | S / N | posição anotada: ______ |

## 3. Teste de RF
Ver [[roteiro-teste-placa-rf]] §3 (condições R0 a R4, critério de 6 dB como **estimativa**).

## 4. Decisão após o mockup
| Resultado | Ação |
|---|---|
| Tudo aprovado | Registrar cotas em `DIMENSOES.md`, fechar D6 e seguir para o 3D detalhado |
| `T` > 7,5 | Escolher o anel (2 ou 4 mm) e rodar `blockout_v04.py -- T A` |
| `T` > 11,5 | Voltar à v0.3 (XIAO + módulo) ou amp sem breakout |
| Antena reprovada | Girar a placa ou deslocar a bateria; se falhar, rever a placa |

Alternativas completas em [[alternativas-hardware]].

## 5. Gabaritos 1:1 do v0.4 (2026-12-14)

`hardware/mecanica/mockup/gabarito-puck-A4.svg` (tampas, parede, placa Ø36,5, bateria, amp, speaker, mic, botões) e
`gabarito-dock-A4.svg` (base 65 × 65 com fenda 35→52 e escora de **31,9 mm** (CAD com dobradiça; antes 33 e 34,5 mm, corrigidos)). Gerados por
`layout-v01/gabaritos.py`; impressão não testada. A antena cerâmica e a espessura `T` não estão nos gabaritos.
O dock aberto fica com o topo do puck a ≈ 74 mm do chão (puck de 22 mm de espessura), não 55 mm.
