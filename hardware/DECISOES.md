# Decisões de hardware — DeskMind

Registro das decisões que destravam o esquema elétrico, a mecânica/3D e o teste
online. **Nada aqui substitui medição com paquímetro e mockup físico.**

- **Data:** 2026-12-11 (revisão documental em 2026-12-12)
- **Status geral:** decisões provisórias até o esquema e o mockup do puck.
- **Fontes:** `docs/01 - Handoff 3D e Baterias.md`, `latex/secoes/04-hardware.tex`,
  `latex/secoes/06-produto.tex` e os datasheets em `hardware/datasheets/`.

## Resumo

| ID | Decisão | Status |
|---|---|---|
| D0 | Duas fases: bancada (agora) e produto compacto (depois) | Fixa para planejamento |
| D1 | Produto: tela redonda GC9A01 **integrada à placa Waveshare ESP32-S3-LCD-1.28** (D2, 2026-12-14); bancada: ST7789V 1,69" | Provisória até confirmar a espessura da placa |
| D2 | Produto: **Waveshare ESP32-S3-LCD-1.28** (troca aprovada em 2026-12-14; substitui XIAO ESP32S3 + módulo de tela; ver `docs/alternativas-hardware.md` P-08); bancada: DevKitC-1 N16R8 | Provisória: depende da espessura da placa ≤ 7,5 mm, da corrente de carga e do teste de RF |
| D3 | Bateria do puck: LiPo 603040 800 mAh; a 603450 não cabe | Provisória até o mockup |
| D4 | Carga: carregador ETA6096 da placa Waveshare (esquema V1.1: R3 = 360 kΩ = **500 mA**, ≈ 0,63 C na 603040, aceitável se a bateria aceitar; revisão antiga: 1 A, a reduzir; **ler o R3 na placa**); antes: SGM40567 da XIAO (~100 mA); BQ24074 só alternativa com boost; TP4056 na bancada | **Reaberta** pela troca de placa (D2) |
| D5 | Áudio: ICS-43434 + MAX98357A; alto-falante no puck se couber | Provisória até a pilha mecânica |
| D6 | Puck de Ø 60 × 22 mm (aprovado em 2026-12-14); dock passivo (sem eletrônica no MVP) | Aprovada; confirmar com o teste de RF e o mockup |
| D7 | Modelo 3D só com dimensão oficial ou medida, com fonte registrada | **Regra obrigatória** |
| D8 | Teste online: navegador (Web Speech) + ponte Python + Ollama | Aprovada para o MVP |

> **Revisão 2026-12-14 (troca de placa):** o usuário aprovou trocar XIAO ESP32S3 + módulo GC9A01
> pela placa integrada Waveshare ESP32-S3-LCD-1.28 (US$ 15,99 contra ≈ US$ 20–22,5; P-08). Onde as
> seções D1–D5 abaixo falarem de XIAO, SGM40567, antena FPC ou módulo GC9A01 separado, vale esta
> nota: elas são o registro da decisão anterior. **Pendências da troca:** espessura da placa com a
> tela (**medida em 2026-12-15 no STEP oficial: 7,9 mm até o topo dos headers 2×10, 6,7 mm sem eles; o limite do puck é 7,5 mm: decidir entre retirar os headers ou aumentar T**), resistor de carga (V1.1 = 500 mA, resolvido), posição da antena
> cerâmica, BOOT/RESET sob a bateria (gravação por USB com auto-reset do CH343P, não testada).

## D0 — Duas fases

**Fase A — bancada (agora).** Validar eletrônica, firmware, ponte e o teste
online sem compromisso com o puck:

- ESP32-S3-DevKitC-1 N16R8;
- display ST7789V 1,69" (maior, mais fácil de depurar);
- INMP441, MAX98357A, alto-falante 8 Ω 3 W;
- TP4056 + LiPo 603450 **fora** do gabinete;
- USB-C e protoboard.

**Fase B — produto compacto.** Só depois de a bancada e o teste online passarem:

- XIAO ESP32S3;
- GC9A01 1,28" redonda;
- ICS-43434;
- MAX98357A + alto-falante;
- LiPo 603040 800 mAh;
- carregador/power-path integrado da XIAO (D4); o BQ24074 fica arquivado como
  alternativa para recarga rápida;
- puck Ø 60 × 22 mm + dock passivo.

**Nota histórica:** a Fase B listava um BQ24074 com *power-path* antes do D4. A
opção foi preservada como alternativa arquivada, não como BOM do MVP.

**Gate:** não congelar a Fase B antes de (1) teste online aprovado, (2) esquema
revisado e (3) mockup de encaixe aprovado.

## D1 — Tela

- **Produto:** GC9A01 1,28", 240 × 240, SPI, 3,3 V. É a única opção que combina
  com a abertura redonda do modelo sem mascarar cantos.
- **Bancada:** ST7789V 1,69" (240 × 280), que já está na BOM e tem área maior
  para depuração.
- **Por que não ST7789V no produto:** o módulo é 31,5 × 39,0 mm e a área ativa é
  retangular; atrás de uma janela redonda os cantos são perdidos e a UI precisa
  ser recortada. A diagonal do módulo (50,1 mm) até cabe em um vão de 56 mm, mas
  o resultado visual não é o do modelo.
- **Gate:** confirmar se o módulo GC9A01 comprado tem **PCB redondo** (~39–40 mm)
  ou quadrado. Se for quadrado (40 × 40 mm, diagonal 56,6 mm), ele **não cabe**
  no vão de 56 mm; nesse caso, usar a versão redonda ou aumentar o puck para
  ≥ 64 mm.

## D2 — Placa (MCU)

- **Produto:** XIAO ESP32S3. Dimensão oficial do datasheet: **21 × 17,8 × 5,0 mm**
  (sem os headers; com headers Pré-soldados a altura aumenta). Cabe no puck;
  a DevKitC-1 (62,74 × 25,4 mm) não cabe.
- **Bancada:** DevKitC-1 N16R8, por ter mais pinos expostos e USB de debug.
- **Gate — orçamento de GPIO:** a XIAO expõe 14 pinos, mas parte é alimentação,
  USB, LED e strapping. O mapa precisa provar que cabem:
  display (SCK, MOSI, CS, DC; RST/BL podem ser fixos ou PWM), I2S do microfone
  (BCLK, WS, SD), I2S do amplificador (BCLK, LRCLK, DIN), 2 botões e ADC da
  bateria. Se faltar pino, avaliar XIAO ESP32S3 Plus (mais GPIO), compartilhar
  BCLK/WS entre mic e amp ou usar PCB própria.
- **Consequência:** o firmware da bancada (DevKitC-1) e o do produto (XIAO) terão
  mapas de pino diferentes; o mapa oficial será fechado no esquema.

## D3 — Bateria e geometria do puck

**Correção importante:** a 603450 (6 × 34 × 50 mm) **não cabe** em um puck
redondo de Ø interno 50–56 mm. A face de 34 × 50 mm tem diagonal
`√(34² + 50²) = 60,5 mm`; para acomodá-la seriam necessários Ø interno
≥ 61–62 mm e Ø externo ≥ 66–68 mm, o que contraria o puck de Ø 60 mm (interno
~56 mm) definido em D6.

- **Decisão:** LiPo **603040** (6 × 30 × 40 mm, ~800 mAh, sem datasheet oficial).
  A face tem diagonal `√(30² + 40²) = 50,0 mm`; em um vão de Ø 56 mm sobram
  ~3,0 mm no canto (~2,3 mm com inchaço de 0,5 mm). Com 0,5 mm de folga e espuma,
  o encaixe é viável.
- **Autonomia esperada:** ~2,5–4 h (consumo médio 150–200 mA, com 30–40% de
  desconto). É menor que as 3–6 h estimadas para a 603450; o modelo compacto é
  o critério.
- **Se a autonomia for prioridade:** usar a 603450 no **dock** (base de 10–12 mm)
  ou aumentar o puck para 67–68 mm. A 103450 (10 × 34 × 50 mm) tem a mesma
  diagonal de 60,5 mm e também exige puck de 67–68 mm; fica descartada para o
  puck de Ø 60 mm.
- **Regra de encaixe:** para uma célula `a × b` em cavidade circular `D`,
  exigir `√(a² + b²) + 2·folga ≤ D`. Usar folga ≥ 0,5 mm por lado; nunca
  comprimir a célula.
- **Pendência:** medir a célula real com paquímetro (pode variar ±0,5 mm) e
  prever inchaço de 0,5 mm. Sem datasheet, tratar como **medido**, não oficial.

## D4 — Carga e energia (fechado em 2026-12-11)

- **Descoberta:** a XIAO ESP32S3 **já integra** carregador SGM40567 (~100 mA) e
  *power-path* (MOSFET P + Schottky). O BQ24074 do registro inicial duplicava
  essa função; a saída `OUT` fica em ~4,4 V, **não em 5 V regulado**, e o
  datasheet da XIAO só aceita 5 V externo no pino `5V` (com Schottky) ou bateria
  no `BAT`. O pino `3V3` **não** pode ser usado como entrada.
- **Decisão:** usar o **carregador/power-path integrado da XIAO** no MVP.
  USB-C 5 V -> pino `5V`; bateria -> `BAT+`/`BAT-`; **sem BQ24074**. Carga
  ~100 mA (~8 h para 800 mAh), aceitável para recarga noturna; menos peças,
  calor e altura.
- **BQ24074:** fica como **alternativa arquivada** para uma futura versão de
  recarga rápida (400–500 mA). Se voltar, exige *boost* 5 V/1 A entre o `OUT` e
  o pino `5V` da XIAO, `BAT` da XIAO desconectado, mais área e teste térmico.
- **Bancada:** TP4056 + 603450 externa, somente sob supervisão; para rodar só na
  bateria, usar *boost* 5 V/1 A com fusível/chave para a DevKitC (não ligar a
  bateria direto no `5V` nem no `3V3`).
- **Proteção:** célula com PCM/proteção; PTC/fusível 1 A em `BAT+`; conector
  keyed ou P-MOSFET contra inversão; TVS na entrada USB/pogo; 5,1 kΩ em CC1/CC2
  se o USB-C for de painel; test points de `VBAT`, `VBUS`, `3V3`, `GND`.
- **Consequência:** o puck não tem BQ24074 nem *boost*; a recarga é lenta. Se
  isso virar problema, revisar D4 e mover a carga para o dock ou aceitar o
  BQ24074 + boost.

## D5 — Áudio

- **Microfone:** ICS-43434 (3,50 × 2,65 × 0,98 mm, oficial) no produto; INMP441
  (4,72 × 3,76 × 1 mm, oficial) na bancada. Os breakouts têm dimensões próprias
  e precisam ser medidos; o datasheet do componente não define a placa breakout.
- **Amplificador:** MAX98357A (I2S, 3,2 W em 4 Ω com 5 V; usar 8 Ω para bateria).
- **Alto-falante (2026-12-14):** Soberton **SP-1511S-2**, 8 Ω, 15 × 11 × 2,85 mm,
  700 mW, 200 Hz–3,4 kHz, ~83 dB (100 mW), porta no topo `[DigiKey]`. Escolhido pela
  faixa de voz (o 20 × 14 SP-2014F só vai de 900 Hz a 20 kHz). **Som para a lateral
  direita** (3 horas), com junta de espuma entre a porta e a grelha. O "3 W" da BOM
  de bancada **não** vale para o produto: o MAX98357A entrega 0,77–0,93 W a 3,7 V e
  este alto-falante aguenta 0,7 W; usar ganho de 3 dB (GAIN_SLOT em VDD por 100 kΩ)
  e limitar o volume no firmware. Se a pilha não fechar, a alternativa é o dock.
- **Gate (revisto):** a pilha em Z é tela (5,1 mm, estimada do STEP da Waveshare) +
  bateria (6,5) + XIAO (5,0) + 4 folgas (2,0) = 18,6 mm; o speaker e os botões
  ficam na lateral, e o amp (3,0 mm) divide a camada da XIAO. Fecha em 19,0 mm
  internos com 0,4 mm de sobra: ver `mecanica/PROJETO-CARCACA.md`.

## D6 — Puck e dock

- **Puck (aprovado em 2026-12-14):** Ø externo 60 mm, espessura 22 mm, parede lateral
  2,0 mm, tampas de 1,5 mm, Ø interno 56 mm, altura interna 19 mm. Substitui o
  Ø 58 × 20 (parede 2,5; interno 53 × 15), que não fechava: faltava altura para a
  antena FPC da XIAO (17,5 mm) e para a pilha (18,6 mm). Verificado por
  `mecanica/layout-v01/layout_v01.py`.
- **Dock:** passivo no MVP (suporte dobrável). Opcional: 2 contatos pogo (5 V/GND)
  para carga; sem eletrônica no dock. Se o carregador for movido para o dock no
  futuro, prever espaço e 3–4 contatos.
- **Fixação:** bossas M2/M2,5, dois pontos de fixação da PCB, guias da bateria,
  abertura USB-C, grade acústica e janela da tela.
- **Gate:** teste de RF da antena (a cargo do usuário) e, se possível, mockup de
  papelão em Ø 60 × 22 mm antes de qualquer malha 3D.

## D7 — Ferramenta do modelo 3D e do STEP (2026-12-14, provisória)

- **Decisão:** blockout e verificação visual no Blender 5.3 (`modelo3d/blockout_v04.py`); **modelo sólido e STEP em CadQuery 2.8.0** (`modelo3d/cad_v05.py`). Rust descartado (exigiria toolchain e refazer o que já existe; STEP de corpo com furos não verificado nas bibliotecas Rust).
- **Instalação (autorizada pelo usuário em 2026-12-14):** venv isolada em `C:\Users\supor\AppData\Local\Temp\claude\s\616579296308\scratchpad\venv_cad` (Python 3.13.2, `pip install cadquery`). **É pasta temporária e pode ser apagada**: para refazer, `python -m venv <pasta>` e `pip install cadquery`. Nada foi instalado no Python do sistema.
- **Padrão assumido até haver dados:** T = 7,5 mm, anel 0 (ver `PARAMETROS-CARCACA.md` §6). Trocar com `python cad_v05.py T A`.
- **Verificado:** o STEP do puck relê com 14 sólidos (corpo, tampa, 4 parafusos, 8 envelopes) em x ±30, z 0–22; o do dock, 2 sólidos (65 × 65 × 8). Sem interseção envelope × casca com T = 7,5/A = 0 e T = 9,5/A = 2.
- **Não verificado:** abertura dos STEP num CAD de terceiros (FreeCAD, Fusion etc.); impressão; toda a lista de "não modelado" (dobradiça, pino, detente, entalhes de alavanca, guias da bateria).

## Requisito de compra da célula (2026-12-15) — decisão de projeto, provisória
Motivo: a foto de uma 603040 de varejo (ZECA, 600 mAh) tem ~52 mm com o PCM em fita (diagonal ~60 mm), maior que o espaço do puck (envelope do CAD 31 × 41, Ø interno ~56 mm). Não existe datasheet de fabricante achado para a 603040 (só anúncios; espessura 5,8–6,0 e conectores divergentes).
Só comprar célula que o vendedor/fabricante confirme por desenho ou medição:
- dimensões **máximas incluindo o PCM e a fita**: ≤ 6,3 (esp.) × 31 × 41 mm (diagonal ≤ 51 mm);
- PCM integrado (proteção), com cabo para o **MX1.25 de 2 pinos** da placa, polaridade VBAT no pino 1 (esquema V1.1) — conferir o conector físico;
- capacidade nominal declarada e **taxa de carga máxima** informada (a placa carrega a 500 mA; para 800 mAh é ≈ 0,63 C).
Se nenhuma atender, alternativas a avaliar (não pesquisadas): célula menor (ex.: 502535/503035) com perda de autonomia, ou PCM dobrado sobre o corpo sob encomenda. Registrar a medição da célula comprada em `DIMENSOES.md` antes de fixar o CAD.

**Escolha (2026-12-16, delegada pelo usuário: "escolhe") — provisória:**
1. **Plano A:** comprar a 603040 só de vendedor que confirme por desenho ou medição o conjunto com PCM e fita ≤ 6,3 × 31 × 41 mm (critérios acima). Pedir o desenho **antes** de comprar; comprar 2 unidades para ter margem.
2. **Plano B (se nenhum vendedor confirmar):** célula menor da classe 503035/502535, aceitando perder autonomia. Não pesquisada: antes de comprar, achar medidas confirmadas e recalcular a taxa de carga (a 500 mA a C-rate sobe quando a capacidade cai).
   **Plano B pesquisado (2026-12-16, o usuário respondeu "2"):** a especificação oficial da PKCell para a **LP503035 500 mAh** (`LP503035.pdf`, DigiKey) dá **máx. 5,3 × 30,5 × 38,0 mm incluindo o PCM** (diagonal 48,7 mm: cabe no puck, ~7 mm de folga), 450 mAh mín. / 500 típ., fios UL1007 24 AWG de 20 ± 3 mm **sem conector** e **corrente máxima de carga de 250 mA (0,5 C)**. Problema: a placa carrega a ~500 mA (R3 = 360 kΩ), que seria **1,0 C** nessa célula, o dobro do máximo do fabricante. Para usar o plano B é preciso **reduzir a carga para ≤ 250 mA** (trocar o R3 da placa por um resistor maior; a fórmula do ISET do ETA6096 não tem fonte no datasheet; ver a estimativa logo abaixo) ou aceitar descumprir o limite (não recomendado).
   **Estimativa do R3 para ≤ 250 mA (2026-12-16, ajuste de 3 pontos, NÃO é fonte oficial):** pontos do datasheet 82 kΩ = 2 A e 150 kΩ = 1,2 A, mais 360 kΩ ≈ 500 mA (Waveshare). Dois ajustes: I ≈ 180/R (kΩ → A) e I ≈ 204/(R + 20). Resultado: **820 kΩ (E24) dá ≈ 220 a 243 mA** (abaixo de 250 nos dois ajustes); 750 kΩ daria 240 a 265 mA (pode passar do limite). Carga a corrente constante de 500 mAh levaria ≈ 2,1 a 2,3 h, fora a fase de tensão constante. **Alerta:** o datasheet fixa a corrente de **terminação em 130 mA** (típ.); com 500 mAh isso é ≈ 0,26 C, então a carga termina antes de a célula chegar ao topo (menos capacidade útil que a nominal; não quantificado). Verificar por medição de corrente com amperímetro antes de confiar. Falta confirmar o encapsulamento e a posição do R3 na placa real. Autonomia: 500 mAh contra 800 mAh (−37 %). Não li a versão da Mouser (timeout); só a da DigiKey.
3. **Descartado:** esperar medir uma célula que provavelmente não cabe (a foto do vendedor dá ~52 mm); PCM dobrado sob encomenda (prazo e custo não pesquisados).
4. **Gate:** o CAD do puck não é fixado antes de a célula comprada ser medida e registrada em `DIMENSOES.md`. Até lá vale o envelope 31 × 41 mm.
Origem: decisão de projeto (análise), sem fonte de fabricante; nenhuma medida nova foi inventada.

## Aba do módulo LCD (2026-12-15) — decisão PROVISÓRIA
- Fato (STEP oficial): o módulo de vidro tem uma aba de ±7,6 mm que passa 3,2 mm do círculo Ø35,6 no lado do USB-C.
- Decisão: **manter o entalhe (bolso de relevo) no bisel/corpo** do puck em vez de subir a altura em ~1,1 mm. Motivo: preserva o Ø60 × 22 e a espessura T=6,7 já fechada; custo: um pequeno entalhe visível no bisel e uma lasca residual de 0,9 mm³ (corpo) / 0,17 mm³ (bisel) não localizada no CAD, a conferir na peça impressa.
- Alternativa descartada por ora: subir H em ~1,1 mm (puck mais alto). Reabrir se a impressão mostrar a aba encostando ou o entalhe feio.
- Fonte: verificação sólido-a-sólido do CAD (variante T=6,7); nada impresso.
