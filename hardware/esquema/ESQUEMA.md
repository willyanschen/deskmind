---
title: "DeskMind — Esquema Elétrico"
aliases:
  - Esquema DeskMind
  - Esquema elétrico
tags:
  - deskmind
  - hardware
  - eletronica
  - esquema
projeto: DeskMind
status: rascunho
atualizado: 2026-12-14
---

# DeskMind — Esquema Elétrico (rascunho)

Contrato elétrico do produto compacto e da bancada. Este documento fecha a
**árvore de energia**, o **pin map** e as **proteções** antes do KiCad, da
protoboard e do modelo 3D. As cotas mecânicas ficam em
[`../mecanica/DIMENSOES.md`](../mecanica/DIMENSOES.md); as decisões, em
[`../DECISOES.md`](../DECISOES.md).

> [!warning] D2/D4 revistos em 2026-12-14 — placa Waveshare ESP32-S3-LCD-1.28
> O produto passou da XIAO ESP32S3 + módulo GC9A01 para a placa integrada **Waveshare
> ESP32-S3-LCD-1.28** (MCU + tela + IMU + carregador **ETA6096** + conector MX1.25).
> A corrente de carga padrão é **1 A**, alta para a 603040 de 800 mAh: **reduzir** (ver §2).
> As opções de carga com XIAO (SGM40567, ~100 mA) e o mapa de pinos da XIAO foram
> substituídos. O projeto não usa Git: o raciocínio antigo (XIAO) segue só em `hardware/DECISOES.md`
> (seções D1–D5, como histórico) e em `docs/auditoria-hardware.md`.
> Fontes: wiki e esquema oficial da Waveshare (`docs/alternativas-hardware.md`, P-08).

## 1. Escopo e premissas

- **Produto:** Waveshare ESP32-S3-LCD-1.28 (GC9A01 1,28" integrada), ICS-43434,
  MAX98357A, LiPo 603040 800 mAh, puck Ø60×22 mm e dock passivo.
- **Bancada:** DevKitC-1 N16R8, ST7789V 1,69", INMP441, MAX98357A, TP4056 e
  603450 **fora** do gabinete.
- **USB-C:** só energia no MVP; dados por Wi-Fi.
- **Lógica:** 3,3 V. O amplificador e o alto-falante são a única carga de maior
  corrente.
- **Não** usar a 603450 no puck: a diagonal da face é 60,5 mm e não cabe no
  Ø interno de ~56 mm.
- **Não** usar `3V3` da placa como entrada de energia: alimentar só pelo USB-C ou pela
  bateria no conector MX1.25. LDO da placa: ME6217C33M5G (800 mA).

## 2. Arquitetura de energia

### Opção A — carregador ETA6096 da placa Waveshare (decisão de 2026-12-14)

```mermaid
flowchart LR
  USB["USB-C 5 V"] --> P["Placa Waveshare<br/>ETA6096 + LDO 3V3"]
  BAT["LiPo 603040<br/>protegida"] -->|"MX1.25"| P
  P -->|"3V3"| M["ICS-43434<br/>I2S"]
  P -->|"3V3"| A["MAX98357A<br/>I2S"]
  BAT -->|"VBAT 3,7–4,2 V"| A
  A --> S["SP-1511S-2 8 Ω"]
  P --> B["PTT / Mute"]
```

- **Recarga:** USB-C da placa; a bateria vai no conector **MX1.25 de 2 pinos** da placa.
  No esquema, **P1 pino 1 = VBAT (+) e pino 2 = GND**; conferir qual é o pino 1 no conector físico
  (a placa é a referência) antes de ligar a 603040: cabo invertido pode danificar o carregador.
- **Corrente de carga (revisão V1.1 do esquema, 2026-12-14):** o ISET do ETA6096 é o **R3 = 360 kΩ**, e a
  tabela do próprio esquema dá 360 kΩ → **500 mA**, 160 kΩ → 1 A, 82 kΩ → 2 A, 66 kΩ → 2,5 A. Para a 603040 de
  800 mAh, 500 mA é ≈ 0,63 C: aceitável se a bateria aceitar ≥ 0,63 C (a 603040 de varejo **não tem datasheet**; ver a
  etiqueta). **A revisão antiga do esquema (PDF do wiki) mostrava R3 = 160 kΩ = 1 A**: a placa que chegar pode ser
  de qualquer uma, então **ler o R3 na placa e medir a corrente antes de carregar** (o roteiro de teste cobre isso).
  Se a bateria exigir ≤ 0,5 C (400 mA), trocar o R3 por um valor maior; o valor exato **não** sai da tabela e
  precisa do datasheet do ETA6096, que não li. A wiki cita "R15", que não corresponde a nenhuma das duas revisões lidas.
- **Medição de bateria:** divisor já na placa, em **GPIO1**: **R4 200 kΩ e R7 100 kΩ** no V1.1 (fator 1:3, bate com a wiki);
  a revisão antiga mostrava 100 kΩ/100 kΩ (fator 1:2). Com 1:3, 4,2 V → 1,4 V no ADC. Calibrar com multímetro.
- **Corrente do 3V3:** LDO de 800 mA para ESP32-S3 com Wi-Fi + backlight + IMU + mic; medir o pico.
- **Vantagens:** menos peças, conector de bateria na placa (resolve o achado A-04), sem FPC.
- **Cuidados:** bateria com proteção (PCM); sem proteção de polaridade documentada no conector.

### Opção B — BQ24074 + boost 5 V (alternativa arquivada)

> Escrita para a XIAO (pino `5V`/`BAT`); com a placa Waveshare precisaria de revisão (ETA6096 e MX1.25).

```text
USB-C 5 V -> BQ24074 IN
LiPo      -> BQ24074 BAT
BQ24074 OUT (~4,4 V) -> boost 5 V / 1 A -> Schottky -> XIAO 5V
XIAO BAT+ / BAT-: desconectados
```

- **Não** ligar `OUT` do BQ24074 direto no pino `5V` da XIAO: a saída não é
  5 V regulado e o datasheet pede 5 V externo regulado.
- **Não** ligar `OUT` do BQ24074 no pino `3V3`: o datasheet proíbe usar `3V3`
  como entrada.
- **Carga:** 400–500 mA; configurar `ISET`, `ILIM`, `TS` e `TMR` conforme o
  datasheet. A dissipação linear a 500 mA é ~0,4 W; testar a térmica no puck.
- **Custo:** BQ24074 + boost + indutor + capacitores + mais área; só compensa se
  a recarga em ~2 h for obrigatória.

### Opção C — rejeitada

Ligar a saída de um carregador externo no pino `3V3` da XIAO. O datasheet é
explícito: `3V3` não é entrada de energia.

### Trilhos

| Trilho | Fonte | Cargas | Observação |
|---|---|---|---|
| `VBUS_5V` | USB-C ou pogo 5 V | carregador ETA6096, amp (opcional) | Usar Schottky/ideal diode se houver duas fontes |
| `VBAT` | LiPo 603040 protegida | placa (MX1.25), MAX98357A | 3,7–4,2 V; PTC/fusível 1 A |
| `3V3` | LDO da placa (800 mA) | tela, IMU, ICS-43434, botões, lógica | Não usar como entrada |
| `GND` | Comum | Todas as cargas | Estrela no ponto da bateria/carregador |

### Bateria, proteção e medição

- **Célula:** 603040 3,7 V 800 mAh, com PCM/proteção; o cabo precisa casar com o **MX1.25 de 2 pinos**
  (os anúncios de 603040 trazem JST-PH 2,0 ou SH 1,0 de 3 fios: **trocar o conector**, com polaridade conferida).
- **Proteção:** PTC/fusível de 1 A em série com a bateria; TVS no USB e no pogo.
- **Medição:** feita na placa (divisor R4 200 kΩ / R7 100 kΩ no esquema V1.1, em GPIO1); não montar divisor externo.
- **Autonomia esperada:** 2,5–4 h com Wi-Fi, tela e áudio em uso moderado;
  medir o consumo real antes de fechar a promessa.

## 3. Pin map do produto (Waveshare ESP32-S3-LCD-1.28)

**Já usados pela placa (esquema oficial):** LCD GPIO8 (DC), 9 (CS), 10 (CLK), 11 (MOSI), 12 (RST), 40 (BL);
IMU GPIO6 (SDA), 7 (SCL), 47 (INT1), 48 (INT2); bateria GPIO1; BOOT GPIO0; USB nativo 19/20.
**Livres nos headers de 1,27 mm:** 2, 3, 4, 5, 13–18, 21, 33–39, 41, 42, 45, 46. Evitar os de
*strapping* (0, 3, 45, 46). A Waveshare avisa que a foto do pinout difere do esquema: **vale o esquema**.

| Função | GPIO | Direção | Observação |
|---|---|---|---|
| I2S BCLK (mic + amp) | GPIO4 | saída | Barramento compartilhado; série 33 Ω |
| I2S WS / LRCLK | GPIO5 | saída | Barramento compartilhado |
| Mic SD (dados) | GPIO13 | entrada | Pull-down 100 kΩ |
| Amp DIN | GPIO14 | saída | Série 33 Ω |
| Amp SD_MODE (mute por hardware) | GPIO17 | saída | Alto = ligado; GPIO livre permite mute real |
| Botão PTT | GPIO15 | entrada | Pull-up interno ou 10 kΩ; ativo em nível baixo |
| Botão Mute | GPIO16 | entrada | idem |
| Reservas | GPIO2, 18, 21 | — | Livres |

### Consequências do mapa

- **Backlight com PWM** (GPIO40) e **CS/RST do display** já resolvidos pela placa; sem corte de recursos.
- **UART0** fica com o CH343P (USB-UART) da placa; a depuração pode usar USB nativo ou o CH343P.
- **IMU QMI8658** detecta puck em pé/deitado (dock aberto/fechado) sem hardware extra.
- **Mute por hardware:** GPIO17 corta `SD_MODE` do amp. O mic em si **não** é cortado: o mute da
  captura continua por firmware, salvo chave dedicada na linha `SD` ou no `VDD` do mic.
- **Mapa a conferir:** os GPIOs acima foram lidos do esquema da Waveshare; confirmar no header
  fisicamente antes de pedir a placa.

## 4. Pin map da bancada (DevKitC-1)

| Função | Pino DevKitC | GPIO | Observação |
|---|---|---|---|
| I2S mic BCLK | — | GPIO4 | INMP441 SCK |
| I2S mic WS | — | GPIO5 | INMP441 WS |
| I2S mic SD | — | GPIO6 | *Pull-down* 100 kΩ |
| I2S amp BCLK | — | GPIO15 | MAX98357A BCLK |
| I2S amp LRCLK | — | GPIO16 | MAX98357A LRCLK |
| I2S amp DIN | — | GPIO17 | MAX98357A DIN |
| Amp SD_MODE | — | 3V3 | Habilitado |
| Display SCK | — | GPIO12 | ST7789 SCL |
| Display MOSI | — | GPIO11 | ST7789 SDA |
| Display CS | — | GPIO10 | ST7789 CS |
| Display DC | — | GPIO9 | ST7789 DC |
| Display RST | — | GPIO14 | ST7789 RES |
| Display BL | — | GPIO13 | PWM de brilho |
| Botão PTT | — | GPIO1 | *Pull-up* interno |
| Botão Mute | — | GPIO2 | *Pull-up* interno |
| Bateria (ADC) | — | GPIO7 | ADC1; calibrar |
| Alimentação | 5V / GND | — | Comum a todos |

**Energia da bancada:** o USB-C alimenta a DevKitC-1 e o TP4056 carrega a
603450. Para rodar **só na bateria**, usar um *boost* 5 V/1 A (com fusível e
chave) da bateria para o pino `5V` da DevKitC; **não** ligar a bateria direto no
`5V` (3,7–4,2 V não é 5 V) nem no `3V3`.

## 5. Circuitos por bloco

### 5.1 USB-C e pogo

- **USB-C da placa Waveshare:** usar o conector da própria placa (esquema com 5,1 kΩ em CC1/CC2).
  Fazer apenas o recorte mecânico (saliência ≈ 3,0 mm além do círculo, 12,81 de largura).
- **USB-C de painel:** se usar receptáculo remoto, prever **5,1 kΩ em CC1 e CC2
  para GND**, TVS (ex.: USBLC6-2SC6), PTC 1 A e 10 µF + 100 nF. Sem os 5,1 kΩ,
  fontes USB-C podem não ligar.
- **Pogo:** 2 contatos `POGO_5V` / `POGO_GND`, keyed, 1 A, dourado. Schottky
  (SS14) ou ideal diode em série com `POGO_5V`; TVS para GND; não usar para
  dados. Se USB e pogo puderem estar presentes ao mesmo tempo, fazer ORing com
  Schottky/ideal diode para não retroalimentar o host.
- **Dados:** D+/D- não são usados no MVP; deixar test points, não rotear para o
  ESP32.

### 5.2 Carregador (opção A)

- `USB-C 5V` -> USB-C da placa; bateria -> **MX1.25** da placa (polaridade conferida).
- **Reduzir a corrente do ETA6096** de 1 A para ≤ 0,5 C da célula antes de carregar a 603040.
- **Não** adicionar TP4056 nem BQ24074 em paralelo com o ETA6096.

### 5.3 Carregador (opção B)

> Alternativa arquivada; não montar no MVP.

- `USB-C 5V` -> `IN` do BQ24074; `BAT` -> bateria; `OUT` -> boost 5 V.
- `CE` em nível baixo para habilitar; `EN1`/`EN2` para limite de entrada
  (100/500 mA); `ILIM` e `ISET` calculados pelo datasheet; `TS` com NTC 10 kΩ
  ou resistor fixo equivalente a 25 °C; `TMR` conforme datasheet.
- `PGOOD` e `CHG` com LEDs e resistores de 1 kΩ; `SYSOFF` em nível baixo para
  operação normal.
- **XIAO `BAT` desconectado**: o carregador da XIAO não deve competir com o
  BQ24074.
- **Boost:** 5 V/1 A, com indutor, 10 µF + 100 nF na entrada e saída; Schottky
  para o pino `5V` da XIAO.

### 5.4 Microfone ICS-43434

- `VDD` = 3V3; `GND`; `SCK` = GPIO4; `WS` = GPIO5; `SD` = GPIO13; `LR` = GND (canal
  esquerdo). Peça: flex EV_ICS-43434-FX com ZIF de 6 vias, passo 0,5 mm (DIMENSOES).
- 100 nF + 1 µF junto ao `VDD`; série 33 Ω em `SCK`, `WS` e `SD`; 100 kΩ
  pull-down em `SD` se o pino ficar flutuante com o mic desligado.
- Trilhas curtas e blindagem/ground guard próximo; não passar `BCLK` ao lado do
  `SD`.

### 5.5 Amplificador MAX98357A

- `VDD` = `VBAT` (3,7–4,2 V) para não depender de 5 V; `GND`; `BCLK` = GPIO4;
  `LRCLK` = GPIO5; `DIN` = GPIO14; `SD_MODE` = GPIO17 com pull-up 100 kΩ para 3V3; `GAIN_SLOT` em
  VDD por 100 kΩ (ganho de 3 dB; ver DECISOES D5). Aberto dá 9 dB e levaria o
  alto-falante de 700 mW acima do limite em 0 dBFS.
- 10 µF + 100 nF + ferrite bead no `VDD`; saída `OUT+`/`OUT-` para o speaker
  com par trançado curto; sem filtro LC no MVP (classe D filterless).
- **Atenção:** picos de até ~650 mA; manter a trilha de `VBAT` curta e separada
  da ADC. Se o speaker for no dock, usar 2 contatos de pogo dedicados e
  trançar o par.

### 5.6 Display GC9A01

- Integrado à placa (Ø32,4 ativo; GC9A01A em SPI interno com os pinos da §3). Sem fiação de display.
- A janela mecânica usa a tela Ø32,4 e a posição do módulo em relação à placa (desenho da Waveshare).

### 5.7 Botões

- PTT: GPIO15 para GND, pull-up 10 kΩ para 3V3, 100 nF; ativo em nível baixo.
- Mute: GPIO16 para GND, pull-up 10 kΩ para 3V3, 100 nF; ativo em nível baixo.
- Opcional: hardware mute cortando `SD_MODE`/`VDD` do amp com transistor, para
  garantir silêncio mesmo se o firmware travar.

### 5.8 Test points

Prever pads rotulados para:

- `VBUS_5V`, `VBAT`, `3V3`, `GND` (2 pontos), `POGO_5V`, `POGO_GND`.
- `I2S_BCLK`, `I2S_WS`, `MIC_SD`, `AMP_DIN`.
- `SPI_SCK`, `SPI_MOSI`, `LCD_DC`, `LCD_RST`.
- `BAT_ADC`, `PTT`, `MUTE`.
- `OUT+`/`OUT-` do amp (ou pads no conector do speaker).

## 6. Conectores

| Conector | Pinos | Uso | Observação |
|---|---|---|---|
| J1 USB-C | VBUS, GND, CC1, CC2 | Carga | Da placa Waveshare |
| J2 Bateria | BAT+, BAT- | LiPo 603040 | MX1.25 2 pinos da placa; polaridade a conferir |
| J3 Speaker | SPK+, SPK- | 8 Ω 3 W | Par trançado; 2 contatos se no dock |
| J4 Pogo | 5V, GND | Dock passivo | Keyed, 1 A, Schottky/TVS |
| J5 Display | — | GC9A01 | Integrado à placa |
| J6 Mic | VDD, GND, SCK, WS, SD, LR | ICS-43434 | LR em GND |
| J7 Amp | VDD, GND, BCLK, LRCLK, DIN, SD, GAIN, OUT+, OUT- | MAX98357A | GAIN conforme ganho |

## 7. Lista mínima para o esquema

- Waveshare ESP32-S3-LCD-1.28 (tela, IMU e carregador integrados).
- ICS-43434 em flex (EV_ICS-43434-FX) e conector ZIF 6 vias.
- MAX98357A (breakout Adafruit ou CI + passivos).
- Speaker SP-1511S-2 (8 Ω, 700 mW).
- LiPo 603040 800 mAh protegida + cabo com MX1.25 (polaridade conferida).
- USB-C da placa, PTC 1 A, TVS.
- Pogo 2 pinos (opcional), Schottky/ideal diode.
- Passivos: 33 Ω, 100 Ω, 1 kΩ, 10 kΩ, 100 kΩ, 100 nF, 1 µF, 10 µF,
  ferrite bead.
- Opção B: BQ24074 + boost 5 V/1 A + indutor + passivos.

## 8. Gates e critérios de aceitação

- [ ] **D4 reaberto:** ler o R3 (ISET) na placa (V1.1: 360 kΩ = 500 mA; revisão antiga: 160 kΩ = 1 A), medir a corrente de carga e só trocar o resistor se a bateria exigir menos.
- [ ] Conferir no conector físico qual é o pino 1 (VBAT) do MX1.25 antes de ligar a bateria.
- [ ] Obter a espessura da placa com a tela (limite 7,5 mm) e a posição da antena cerâmica.
- [ ] Conferir fisicamente o mapa de GPIO (esquema x header).
- [ ] Medir consumo: idle, Wi-Fi, display ligado, áudio em pico.
- [ ] Calcular autonomia com a 603040 real e definir promessa conservadora.
- [ ] Testar carga por 30 min e medir temperatura da carcaça (<45 °C).
- [ ] Verificar que USB-C e pogo não se retroalimentam.
- [ ] Verificar I2S compartilhado entre mic e amp (BCLK/WS comuns).
- [ ] Verificar boot sem pull indevido nos pinos de strapping (0, 3, 45, 46).
- [ ] Medir ruído do amp e intelligibilidade do mic com o speaker ativo.
- [ ] Desenhar o esquema no KiCad e revisar o netlist antes da protoboard.

## 9. Próximo passo

Com a troca de placa (D2) e o D4 reaberto, fechar a corrente de carga e a espessura da placa; depois desenhar o esquema no KiCad (ou Fritzing/veroboard para a
bancada) e só depois levar as dimensões para o mockup e o modelo 3D. O teste
online com microfone do PC continua sendo a última etapa antes do físico.

## Anexo — pinagem dos headers e do conector da bateria, lida do esquema V1.1 (2026-12-15)
Fonte: `hardware/datasheets/placas/waveshare-esp32-s3-lcd-1.28-esquema-v1.1.pdf` (bloco GPIO_OUT e bloco BAT). Numeração dos pinos como no símbolo do esquema (colunas ímpar/par); **qual extremidade física é o pino 1: NÃO verificado** (nem o desenho 2D nem o STEP marcam).
- **J2 (bateria, MX1.25 2 pinos): pino 1 = VBAT, pino 2 = GND** (o resto da Waveshare confirmou só que o terminal "+" vai ao positivo).
- **H1** (ímpar | par): 1 GPIO36 | 2 GPIO46; 3 GPIO35 | 4 GPIO45; 5 GPIO34 | 6 GPIO42; 7 GPIO33 | 8 GPIO41; 9 GPIO21 | 10 GPIO40; 11 GPIO18 | 12 GPIO39; 13 GPIO17 | 14 GPIO38; 15 GPIO16 | 16 GPIO37; 17 GPIO15 | 18 VSYS; 19 GPIO14 | 20 GND.
- **H2** (ímpar | par): 1 GND | 2 GND; 3 VSYS | 4 3V3; 5 GPIO6 | 6 BOOT; 7 GPIO7 | 8 RUN; 9 GPIO8 | 10 GPIO0; 11 GPIO9 | 12 GPIO1; 13 GPIO10 | 14 GPIO2; 15 GPIO11 | 16 GPIO3; 17 GPIO12 | 18 GPIO4; 19 GPIO13 | 20 GPIO5.
- Observação: o esquema da Waveshare diz H1/H2 com GPIO48/47 etc. no bloco do IMU/LCD (internos); os GPIO13 e 14 do produto (MIC_SD, AMP_DIN) estão em H2-19 e H1-19.
