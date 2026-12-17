---
title: "DeskMind — Componentes detalhados e fiação (modelo 3D v0.5)"
tags: [deskmind, hardware, mecanica, 3d]
atualizado: 2026-12-14
---

# Componentes detalhados e fiação (modelo 3D v0.5)

Gerado por `modelo3d/componentes_v05.py` (CadQuery) e montado no Blender por `modelo3d/montagem_v05.py`.
Ligações: `hardware/esquema/esquema-eletrico-v05.svg` (gerado por `gerar_esquema_v05.py`) e `modelo3d/fiacao-v05.json`.
**T = 7,5 mm (padrão) e T = 9,5 mm com anel (`python componentes_v05.py 9.5 2 _T9.5`; saídas `stl_comp_T9.5/`, `fiacao-v05_T9.5.json`, `render-montagem-T9.5-*`).** Em T = 9,5 a placa proxy fica com 8,5 mm (T − 1) e o dorso continua em z = 13,5, então os fios e o corredor são os mesmos; só a tela fica mais grossa. Nada foi soldado, impresso ou testado: o modelo é geometria verificada no CAD.

## O que cada peça é, de onde vem a cota e o que é estimado

| Peça (objeto) | Modelado | Cota oficial (registro `DIMENSOES.md`) | **Estimado por mim** |
|---|---|---|---|
| Placa Waveshare (`Placa_*`) | PCB Ø36,5; módulo e vidro da tela; área ativa Ø32,4; USB-C; conector MX1.25; pads | Ø36,5, área ativa Ø32,4, USB-C 12,81 de largura e ponta a 21,25 do centro | **Espessura T − 1 = 6,5 (proxy; real: TBD)**, divisão componentes 2,4 / PCB 1,6 / tela o resto; módulo Ø35 e vidro Ø33,4; USB-C 3,26 de altura, 8,25 de profundidade, mid-mount; MX1.25 (4,2 × 3,8 × 2,3, posição); **posição e ordem dos pads GPIO (pinout TBD)** |
| Bateria 603040 (`Bateria_*`) | célula 6 × 30 × 40; abas | 6 × 30 × 40 nominal (varejo, sem datasheet) | Abas (2 × 3, em x = +9,5 e +12); **PCM de proteção não modelado (TBD)** |
| Amp MAX98357A (`Amp_*`) | PCB 19,4 × 17,8 × 1,6; CI 3 × 3 × 0,75; 7 pads + 2 saídas | 19,4 × 17,8 × 3,0 (Adafruit); CI 3 × 3 × 0,75 (datasheet) | Posição dos pads (7 a 2,54 mm na borda −Y; OUT± a 3,5 mm na +Y); sem bloco de terminais |
| Alto-falante SP-1511S-2 (`Speaker_*`) | corpo 15 × 2,85 × 11; rebaixo; terminais | 15,0 × 11,0 × 2,85 (varejo) | Rebaixo da membrana; terminais (1,0 × 0,5 × 1,0) |
| Botões B3F-1000 (`Botao_*`) | corpo, êmbolo Ø3,5, 4 terminais | caixa 6 × 6 × 4,3 | Divisão corpo 3,0 + êmbolo 1,3; terminais 0,5 × 1,0 |
| **Pino do botão** (`Botao_*_pino`, **peça nova a imprimir**) | Ø2,8 + flange Ø4,4 | — | Projeto meu (ver achado 1) |
| Microfone ICS-43434 (`Mic_*`) | chip 3,5 × 2,65 × 0,98; cabeça do flex 6,2 × 3,5; cauda 25 mm | chip (datasheet); flex 6,2 × 3,5 e cauda 25 (TDK AN-000088, lido do desenho) | Espessura da cabeça 1,3; furo Ø0,6; largura da cauda 3,5; 6 contatos a 0,5 |
| Fios | 19 fios Ø0,25–0,8 | — | **Todos os diâmetros**; caminhos escolhidos por mim |

Itens **não modelados** (sem dado ou sem lugar definido): PCM da bateria, BOOT/RESET da placa, antena cerâmica,
IMU e demais componentes da face traseira da placa, resistores/capacitores/ferrite/PTC/TVS do esquema, insertos M2.

## Verificação feita (não é teste físico)

- 19 fios e a fita do flex: **zero interseção** com a carcaça, as bossas e as peças; **zero toque entre fios de redes
  diferentes** (folga ≥ 0,05 mm além do diâmetro). Relatório: `modelo3d/relatorio-fiacao.json`.
- O primeiro traçado falhou: 11 colisões e 9 pares de fios se tocando (bossa de 195°, conector, passo de 0,5 do flex).
  Corrigi o traçado e rodei de novo até limpar. Os fios do microfone usam 3 alturas no corredor.

## Achados que mudam o projeto

1. **Botões não funcionam como estavam.** O êmbolo do B3F fica a 1,35 mm da face interna da parede (3,35 mm da externa) e o
   furo é Ø3,5: o dedo não o alcança. Adicionei um **pino impresso** (Ø2,8, flange Ø4,4 retida pela parede):
   `impressao/botao_pino_x2.stl`. Não validei o curso nem a força.
2. **A bateria cobre quase toda a placa.** Todo pad dos headers está sob a projeção da bateria; os fios correm no
   corredor entre a bateria (topo z = 12,0) e o dorso da placa. Com a placa proxy de 6,5 mm o corredor tem 1,5 mm; **se a
   placa for mesmo 7,5 mm, o corredor cai para 0,5 mm e fio de Ø0,6 não passa**. Mais um motivo para medir a espessura.
3. **PCM da bateria.** O 603040 protegido costuma ter a placa de proteção na ponta das abas; o tamanho é TBD e o modelo
   tem só 3 mm de folga até a parede nesse lado, e só no centro.
4. **Passivos sem lugar.** Os resistores de 33 Ω e 100 kΩ, capacitores, ferrite, PTC e TVS do `ESQUEMA.md` não têm onde
   ficar: não há PCB definida. Decisão pendente: placa de circuito pequena (recomendo, a fazer no KiCad) ou peças em linha nos fios.
5. **Mic com fio fino.** O flex tem contatos a 0,5 mm de passo: só aceita fio esmaltado AWG 34–36 (Ø≈0,25), não os Ø0,6 dos demais.
6. **Pinout da placa.** A ordem real dos pinos nos headers define quais fios cruzam; as posições dos pads no modelo
   são nominais. Refazer a fiação depois de conferir o pinout (`componentes_v05.py`, dicionário `pads`).
7. **VBAT do amp** sai por derivação da aba da bateria (não pelo MX1.25), e o PTC de 1 A do esquema não tem posição.

## Arquivos

| Arquivo | O que é |
|---|---|
| `modelo3d/componentes_v05.py` | peças, fiação e verificações |
| `modelo3d/stl_comp/*.stl` | cada peça e a carcaça no quadro do puck |
| `modelo3d/fiacao-v05.json`, `relatorio-fiacao.json` | fios, redes, pads; colisões |
| `modelo3d/deskmind_montagem.blend` | tudo montado (dock aberto/fechado + puck interno) |
| `modelo3d/render-montagem-interno_*.png` | costas, corredor, corte em pilha, corte 3/4 (vistas por trás saem espelhadas) |
| `hardware/esquema/esquema-eletrico-v05.svg` | ligações |
