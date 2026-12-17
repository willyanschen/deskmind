---
title: "DeskMind — Relatório de Pesquisa e Planejamento"
aliases:
  - Relatório DeskMind
tags:
  - deskmind
  - pesquisa
  - planejamento
projeto: DeskMind
status: em-revisao
atualizado: 2026-12-12
---

# DeskMind — Pet Digital ESP32 como Interface de Voz para o Computador

> **Atualização 2026-12-14:** o produto agora usa a **Waveshare ESP32-S3-LCD-1.28** (tela e carregador ETA6096 na placa) no lugar da XIAO + módulo GC9A01. As menções à XIAO neste texto são **históricas**; vale `hardware/DECISOES.md` (D1, D2, D4).

> [!important] Revisão de 2026-12-12 — bancada × produto
> Este relatório nasceu com foco no **protótipo de bancada**. As decisões atuais
> separam dois hardware:
> **Bancada:** DevKitC-1 N16R8, ST7789V 1,69", INMP441, MAX98357A, TP4056 e LiPo
> 603450 1200 mAh externa.
> **Produto:** XIAO ESP32S3, GC9A01 1,28" redonda, ICS-43434, MAX98357A, LiPo
> 603040 ~800 mAh, carregador/power-path integrado da XIAO (D4) e puck
> Ø 60 × 22 mm. O BQ24074 fica arquivado para uma futura recarga rápida.
> Onde este relatório disser apenas “BOM” ou “autonomia”, vale o cenário de
> bancada, salvo indicação em contrário.

> Relatório de pesquisa e planejamento. Documento único, sem firmware, sem assets e sem compras.
> Equipe: **Douglas Milani, Iago Felix, Nickolas Rodolphi, Thiago Andrade e Willyans Chen**. Projeto de aprendizagem e uso pessoal, sem fins comerciais.
> Elaborado em dezembro de 2026. Preços e especificações mudam: confira sempre a fonte e a data indicadas.
> Legenda de confiança: **[Confirmado]** fonte primária/oficial; **[Secundário]** fonte de terceiro; **[Estimativa]** cálculo ou aproximação nossa; **[Pendente]** a validar.

---

## 1. Resumo executivo

DeskMind é um dispositivo portátil em forma de bichinho digital, baseado em ESP32-S3, que funciona como a "cara e a voz" de um assistente que roda no PC. O ESP32 não processa linguagem: ele captura áudio, mostra estados numa telinha e fala. O trabalho pesado (reconhecimento de fala, raciocínio por LLM e execução de ações no Windows) roda num programa-ponte no computador.

A recomendação é uma arquitetura **cliente leve + ponte no PC**:

- **Hardware de bancada:** placa ESP32-S3-DevKitC-1 (N16R8), display IPS 1.69" (ST7789V2), microfone I2S INMP441, amplificador MAX98357A + alto-falante 8 Ω, carregador TP4056 com proteção e bateria LiPo 603450 de 1200 mAh externa. O **produto compacto** usa XIAO ESP32S3, GC9A01 1,28", ICS-43434, LiPo 603040 (~800 mAh), carregador integrado da XIAO e puck Ø 60 × 22 mm.
- **Software embarcado:** captura I2S, wake word local (ESP-SR WakeNet10, que passou a oferecer português) e/ou botão push-to-talk, reprodução de áudio, máquina de estados na tela.
- **Ponte no PC (Python):** WebSocket com o ESP32, ASR (Whisper local via `whisper.cpp` ou API), cliente de LLM (Claude/Gemini), execução controlada no Windows (pywinauto/PowerShell) e TTS local (Piper PT-BR).
- **Segurança:** lista de permissões, confirmação por voz/tela para ações sensíveis, chaves guardadas no Windows (DPAPI/Credential Manager), nunca no ESP32.

O custo de protótipo de bancada recomendado fica na ordem de **R$ 600–900** (estimativa, dez/2026), com uma versão mínima em torno de **R$ 300–450**. A autonomia com escuta contínua deve ficar entre **3 e 6 horas** na 603450 de 1200 mAh e entre **2,5 e 4 horas** na 603040 de ~800 mAh do produto (estimativas conservadoras), insuficiente para "o dia todo" — decisão de projeto importante.

O DeskMind é um **projeto de aprendizagem e uso pessoal**, sem fins comerciais: um acessório de baixo custo que amplia o PC, sem câmera e sem conectividade celular. O Muse Charm (Meta) serve apenas como referência de experiência (pet com personalidade); a proposta é original e aberta.

---

## 2. Objetivo e escopo

### 2.1 O que o DeskMind é
- Um bichinho digital físico, expressivo, que fica na mesa ou é levado no bolso.
- A "boca e os ouvidos" de um assistente de voz que controla o computador.
- Uma interface afetiva: a pessoa fala com o bichinho e ele responde com voz e expressões.

### 2.2 Casos de uso-alvo
1. **Abrir/ focar aplicativos**: "abre o navegador", "traz o editor pra frente".
2. **Montar e enviar prompts**: ditar um pedido e enviá-lo a uma IA no navegador.
3. **Tarefas repetitivas**: criar pasta, renomear arquivos, organizar downloads.
4. **Lembretes e timers** com fala.
5. **Companhia**: presença, humor, reações a toque (`[Secundário]` respaldo em Chesney & Lawson, 2007).

### 2.3 Fora de escopo (nesta fase)
- Câmera, reconhecimento facial, 5G, celular próprio.
- Execução de comandos arbitrários de terminal por voz (proibido por design).
- Processamento de linguagem no próprio ESP32.
- Fabricação em escala, certificação, gabinete injetado, app mobile.
- Compras ou geração de imagens/modelos 3D nesta etapa.

### 2.4 Pergunta central de validação
> Um objeto físico com personalidade faz quem usa aproveitar mais um assistente de voz do que de um app/atalho no PC?

A literatura de adoção de assistentes de voz (`[Secundário]` Octavia & Nugraha, 2024) sugere que **prazer e confiança** pesam na intenção de uso — o que justifica investir em personalidade e em segurança perceptível.

---

## 3. Contexto e referência (Muse Charm)

O Muse Charm foi anunciado pela Meta em dezembro de 2026 como um dispositivo "feito para a sua musa", com tela OLED de 2", 5G, Wi-Fi, Bluetooth, conexão com fones, câmeras frontal e traseira, sensor de impressão digital e venda em lojas Meta Lab por **US$ 299**, com interface personalizável (nome, aparência e voz) e reação ao manuseio.
Fonte: https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/amp/ `[Confirmado — anúncio oficial]`

**O que aprendemos (e o que NÃO copiar):**
- A personalidade e o vínculo são o diferencial, não a ficha técnica.
- Toque e reação física criam afeto.
- **Não copiar** marca, personagem, visual, arquitetura ou qualquer elemento proprietário. O DeskMind deve ter identidade própria e ser explicitamente um projeto aberto de baixo custo.

**Identidade do projeto:** "o bichinho que mora na sua mesa e conversa com o seu PC" — acessível, local-first, sem câmera, sem mensalidade de celular.

---

## 4. Equipe, motivação e uso pretendido

O projeto é desenvolvido pela equipe abaixo, para aprendizagem e uso pessoal, sem fins comerciais.

- Douglas Milani
- Iago Felix
- Nickolas Rodolphi
- Thiago Andrade
- Willyans Chen

**Objetivos de aprendizagem:**
1. Programar o ESP32-S3 (I2S, SPI, Wi-Fi) e integrar periféricos.
2. Entender captura de áudio, wake word, ASR e TTS em português.
3. Integrar LLMs a automação real no Windows com segurança.
4. Projetar e modelar um gabinete 3D para impressão.

**Uso pretendido:** uso pessoal dos integrantes (mesa de trabalho e estudo), em ambiente controlado. Não há preocupação com escala, certificação ou suporte ao cliente.

**Hipóteses a testar entre os integrantes (Pendente):**
1. A voz + presença física aumenta a frequência de uso vs. atalho de teclado.
2. A confirmação por voz não irrita se for só para ações destrutivas.
3. A autonomia de 3–6 h é aceitável com recarga por USB-C no dock.

---

## 5. Requisitos funcionais

| ID | Requisito | Prioridade | Observação |
|----|-----------|-----------|-----------|
| RF-01 | Capturar áudio do usuário | Must | I2S, microfone digital |
| RF-02 | Detectar wake word ou push-to-talk | Must | WakeNet10 PT (confirmar palavra) + botão |
| RF-03 | Mostrar estado (ocioso, ouvindo, pensando, falando, erro) | Must | Bancada: 1,69"; produto: GC9A01 1,28" |
| RF-04 | Reproduzir voz de resposta | Must | I2S + amp + speaker |
| RF-05 | Enviar áudio/texto à ponte no PC | Must | WebSocket Wi-Fi |
| RF-06 | Executar ação no PC após confirmação | Must | pywinauto/PowerShell |
| RF-07 | Confirmar ações sensíveis | Must | Tela + voz/botão |
| RF-08 | Reagir a toque (carinho, cutucada) | Should | Botão/IMU |
| RF-09 | Mostrar expressões/animações | Should | Sprites na tela |
| RF-10 | Ajustar volume/ silenciar | Should | Botão físico + software |
| RF-11 | Recarregar por USB-C | Must | Bancada: TP4056; produto: carregador integrado da XIAO (D4) |
| RF-12 | Modo offline (ASR/TTS local) | Could | Whisper.cpp + Piper |

---

## 6. Requisitos não funcionais

| ID | Requisito | Meta | Nota |
|----|-----------|------|------|
| RNF-01 | Latência de resposta percebida | < 2 s até começar a falar | Depende de ASR+LLM+TTS |
| RNF-02 | Privacidade | Áudio não sai do PC por padrão | Modo local-first |
| RNF-03 | Segurança | Sem execução arbitrária; allowlist + confirmação | Ver Seção 13 |
| RNF-04 | Autonomia | Bancada 3–6 h; produto 2,5–4 h em uso intermitente | `[Estimativa]`; medir |
| RNF-05 | Custo BOM | < R$ 900 no cenário recomendado | `[Estimativa]` |
| RNF-06 | Tamanho | Produto: puck Ø 60 × 22 mm; bancada: corpo maior | `[Estimativa]` até mockup |
| RNF-07 | Robustez | Reinício seguro, watchdog | Firmware |
| RNF-08 | Acessibilidade | Botões físicos, feedback sonoro e visual | — |
| RNF-09 | Manutenção | Componentes de breakout, sem solda SMD obrigatória | Protótipo |

---

## 7. Arquitetura do sistema

```mermaid
flowchart LR
  subgraph DEV["DeskMind (ESP32-S3)"]
    MIC["Microfone I2S\nbancada: INMP441\nproduto: ICS-43434"]
    BTN["Botões\nPTT / Mute"]
    MCU["ESP32-S3\nbancada: DevKitC-1\nproduto: XIAO"]
    DSP["Display\nbancada: ST7789 1.69\"\nproduto: GC9A01 1.28\""]
    AMP["MAX98357A\n+ speaker 8Ω"]
    BAT["Carga + LiPo\nbancada: TP4056/1200\nproduto: XIAO/800 mAh"]
  end

  subgraph PC["Ponte no PC (Python)"]
    WS["Servidor WebSocket"]
    ASR["ASR\nWhisper.cpp / Vosk"]
    BRAIN["Orquestrador\n+ cliente LLM"]
    EXEC["Executor\npywinauto / PowerShell"]
    TTS["TTS\nPiper PT-BR"]
    CFG["Config / allowlist"]
    SEC["Cofre de chaves\nDPAPI / Credential Mgr"]
  end

  subgraph CLOUD["Nuvem (opcional)"]
    LLM["Claude / Gemini\nAPI"]
  end

  MIC --> MCU
  BTN --> MCU
  MCU <--> WS
  MCU --> DSP
  MCU --> AMP
  BAT --> MCU
  WS --> ASR --> BRAIN
  BRAIN <--> LLM
  BRAIN --> EXEC
  BRAIN --> TTS --> WS
  CFG --> BRAIN
  SEC --> BRAIN
  EXEC -. "ações no SO" .-> PC
```

**Decisão-chave:** o ESP32 é "burro de propósito". Ele não roda LLM. Isso mantém custo, consumo e complexidade baixos, e concentra segurança e poder no PC, onde há CPU, disco e o cofre de credenciais do Windows.

**Alternativa descartada:** rodar ASR no ESP32-S3. O chip tem 512 KB SRAM + PSRAM, mas a acurácia de modelos PT-BR embarcados é fraca (ver Seção 11). O custo de experiência seria ruim.

---

## 8. Fluxo de interação e estados

### 8.1 Máquina de estados do dispositivo

```mermaid
stateDiagram-v2
  [*] --> Ocioso
  Ocioso --> Ouvindo: wake word / botão
  Ouvindo --> Pensando: fim da fala
  Ouvindo --> Ocioso: timeout / silêncio
  Pensando --> Confirmando: ação sensível
  Pensando --> Falando: resposta simples
  Confirmando --> Executando: usuário confirma
  Confirmando --> Ocioso: usuário cancela
  Executando --> Falando: resultado
  Falando --> Ocioso: fim do áudio
  Pensando --> Erro: falha
  Executando --> Erro: falha
  Erro --> Ocioso: toque / timeout
```

### 8.2 Sequência de um comando

```mermaid
sequenceDiagram
  participant U as Usuário
  participant D as DeskMind
  participant P as Ponte (PC)
  participant L as LLM
  participant S as Windows

  U->>D: "Ei, [nome], abre o navegador"
  D->>D: wake word + gravação
  D->>P: áudio (WebSocket)
  P->>P: ASR -> texto
  P->>L: texto + contexto de ferramentas
  L-->>P: intenção {abrir_app: "navegador"}
  P->>P: valida contra allowlist
  P->>S: Start-Process / pywinauto
  S-->>P: ok
  P->>P: TTS "Abrindo o navegador"
  P-->>D: áudio + estado "falando"
  D->>U: voz + expressão
```

**Regra de ouro:** o LLM **propõe** uma ação estruturada (JSON), a ponte **valida** e só então executa. O modelo nunca recebe acesso direto ao shell.

---

## 9. Hardware: plataforma e componentes

### 9.1 Comparativo de plataformas

| Critério | ESP32-S3-DevKitC-1 | ESP32-S3-BOX-3 |
|----------|--------------------|----------------|
| Módulo | ESP32-S3-WROOM-1 | ESP32-S3-WROOM-1 |
| Memória | flash/PSRAM conforme variante (N16R8 = 16 MB/8 MB) | 16 MB flash + 16 MB PSRAM |
| Tela | externa | 2,4" 320×240 touch integrada |
| Áudio | externo (mic + amp) | 2 mics + speaker + codecs integrados |
| Sensores | externos | IMU 6 eixos + AHT30 |
| Preço aprox. | R$ 55–120 (ML, dez/2026) | €86 / ~R$ 500–560 importado `[Secundário]` |
| Fontes | datasheet Espressif | docs Espressif; TME; Botland |
| Veredito | **Escolhida** (controle e custo) | Alternativa "pronta" para MVP rápido |

Fontes:

- ESP32-S3-WROOM-1 datasheet v1.8: https://documentation.espressif.com/esp32-s3_wroom-1_wroom-1u_datasheet_en.pdf `[Confirmado]` — LX7 dual-core 240 MHz, 384 KB ROM, 512 KB SRAM, 16 KB RTC SRAM, flash até 16 MB, PSRAM até 16 MB, até 36 GPIO, módulo 18,0×25,5×3,1 mm, −40~85 °C.
- ESP32-S3-DevKitC-1: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/ `[Confirmado]` — contorno citado ~62,74×25,40 mm (validar PDF de dimensões).
- ESP32-S3-BOX-3: https://docs.espressif.com/projects/esp-board-manager/en/latest/references/boards/esp32_s3_box_3.html `[Confirmado]`; dimensões do gabinete **61×66×16,6 mm** (TME) ou 66×61×17 mm (TinyTronics) `[Secundário]`; preço €86 na Botland.
- Preço DevKitC-1 N16R8 R$ 66,99: https://lista.mercadolivre.com.br/esp32-s3-devkitc-1 `[Secundário, volátil]`.

### 9.2 Lista de materiais (BOM) — cenário de bancada

> Esta é a **BOM da bancada**. O produto compacto tem BOM própria e provisória:
> XIAO ESP32S3, GC9A01 1,28", ICS-43434, MAX98357A, LiPo 603040 (~800 mAh),
> carregador integrado da XIAO e puck Ø 60 × 22 mm. Não trate esta tabela como
> lista final de compras do produto.

| # | Componente | Modelo | Qtd | Função | Preço aprox. |
|---|-----------|--------|-----|--------|--------------|
| 1 | Placa | ESP32-S3-DevKitC-1 N16R8 | 1 | MCU | R$ 67 |
| 2 | Display | Waveshare 1.69" IPS 240×280 ST7789V2 | 1 | Rosto/estados | R$ 60–90 |
| 3 | Microfone | INMP441 breakout I2S | 1 | Captura | R$ 28–57 |
| 4 | Amplificador | MAX98357A breakout I2S | 1 | Áudio | R$ 25–48 |
| 5 | Alto-falante | 8 Ω 3 W mini | 1 | Voz | R$ 20–45 |
| 6 | Carregador | TP4056 (com DW01+FS8205) | 1 | Carga LiPo | R$ 5–15 |
| 7 | Bateria (bancada) | LiPo 603450 3,7 V 1200 mAh, externa | 1 | Energia | R$ 60 |
| 8 | Botões | táctil 6×6 mm | 2 | PTT / mute | R$ 2–5 |
| 9 | Passivos | resistores, capacitores, jumpers | — | Suporte | R$ 15–30 |
| 10 | Protoboard/PCB | — | 1 | Montagem | R$ 20–40 |
| 11 | USB-C cabo/fonte | 5 V 2 A | 1 | Alimentação | R$ 15–30 |
| 12 | Opcional IMU | MPU6050 | 1 | Toque/movimento | R$ 15–25 |
| 13 | Opcional RTC | DS3231 | 1 | Hora offline | R$ 15–25 |
| 14 | Opcional microSD | módulo + cartão | 1 | Logs/áudio | R$ 25–45 |

**Total de bancada: ~R$ 430–620 em componentes** (sem frete e sem opcionais), coerente com a faixa R$ 600–900 já montado. `[Estimativa]`

### 9.3 Especificações relevantes dos componentes

- **Display Waveshare 1.69"** — ST7789V2, IPS 240×280, 3,3/5 V, SPI 4 fios, área ativa 27,972×32,634 mm, módulo 31,5×39,0 mm, cantos 4-R5, 8 pinos, backlight máx. 90 mA, CAD/STEP disponível. https://www.waveshare.com/wiki/1.69inch_LCD_Module `[Confirmado]`
- **INMP441** — TDK, 4,72×3,76×1 mm, I2S 24 bits, SNR 61 dBA, −26 dBFS, 60 Hz–15 kHz, 1,4 mA; SD pede pull-down 100 kΩ. https://product.tdk.com/system/files/dam/doc/product/sw_piezo/mic/mems-mic/data_sheet/inmp441.pdf `[Confirmado]`
- **MAX98357A** — ADI, I2S/PCM classe D, 2,5–5,5 V, 3,2 W em 4 Ω a 5 V, ~2,4 mA quiescente, pico até ~650 mA. https://www.analog.com/media/en/technical-documentation/data-sheets/max98357a-max98357b.pdf (Rev 16, 2/26) `[Confirmado]`
- **TP4056** — carregador linear Li-ion, entrada 4–6,5 V, flutuação 4,2 V±1%, até 1 A (RPROG=1 k), trickle 2,9 V, término C/10, standby 40 µA. https://datasheet.lcsc.com/datasheet/pdf/8dab8c6c0b394b645fc6ee886a44f3c7.pdf?productCode=C21713961 `[Confirmado]`. Módulos comuns trazem DW01+FS8205 (proteção) — confirmar no módulo.
- **Bateria 603450 (bancada)** — 3,7 V 1200 mAh, 6×34×50 mm, R$ 59,98: https://www.mercadolivre.com.br/603450-37v-com-3-fios-1200mah-6mm-x-34mm-x-50mm/up/MLBU599331938 `[Secundário, volátil]`. Não cabe no puck; no produto, usar 603040 (~800 mAh, 6×30×40 mm) `[Pendente: medir a célula]`.
- **Carregador do produto** — integrado à XIAO ESP32S3 (~100 mA, power-path), conforme D4; o BQ24074 fica arquivado. `[Confirmado no datasheet local]`
- **Alto-falante 8 Ω 3 W** — faixa R$ 20–45 (ML); 2 W 36 mm por R$ 13,60 em loja nacional; kit 3070 R$ 90–125. `[Secundário, volátil]`

---

## 10. Pinagem e conexões (proposta)

> Mapa **proposto** para a DevKitC-1. Validar contra o esquema oficial antes de soldar. Evitar pinos de strapping (GPIO0, 3, 45, 46) e os usados pelo flash/PSRAM.

| Função | Periférico | Pino ESP32-S3 | Notas |
|--------|-----------|---------------|-------|
| I2S mic BCLK | INMP441 SCK | GPIO4 | — |
| I2S mic WS | INMP441 WS | GPIO5 | — |
| I2S mic SD | INMP441 SD | GPIO6 | pull-down 100 kΩ |
| Mic L/R | INMP441 L/R | GND | canal esquerdo |
| I2S amp BCLK | MAX98357A BCLK | GPIO15 | — |
| I2S amp LRCLK | MAX98357A LRCLK | GPIO16 | — |
| I2S amp DIN | MAX98357A DIN | GPIO17 | — |
| Amp SD_MODE | MAX98357A SD | 3V3 | habilitado |
| Display SCK | ST7789 SCL | GPIO12 | SPI |
| Display MOSI | ST7789 SDA | GPIO11 | SPI |
| Display CS | ST7789 CS | GPIO10 | — |
| Display DC | ST7789 DC | GPIO9 | — |
| Display RST | ST7789 RES | GPIO14 | — |
| Display BL | ST7789 BLK | GPIO13 | PWM de brilho |
| Botão PTT | — | GPIO1 | pull-up interno |
| Botão Mute | — | GPIO2 | pull-up interno |
| Bateria (ADC) | divisor | GPIO7 | ADC1, calibrar |
| Alimentação | 5 V / GND | VBUS/GND | comum a todos |

**Alertas:**
- O MAX98357A pode puxar picos de centenas de mA; usar capacitor de desacoplamento junto ao VDD e trilha curta.
- O TP4056 carrega a bateria; a carga do sistema deve sair da bateria (com proteção), não direto do TP4056 em paralelo sem cuidado.
- Se usar BOX-3 em vez de DevKitC-1, a pinagem é a do conector PCIe/BREAD (16 GPIOs expostos) — muda tudo; refazer o mapa.

---

## 11. Áudio: captura, wake word, ASR e TTS

### 11.1 Wake word
O ESP-SR (https://github.com/espressif/esp-sr) `[Confirmado]` traz o **WakeNet10**, que desde 2026/09/30 suporta **português** (além de chinês, inglês, japonês, francês, alemão, espanhol e russo), com palavra de exemplo `wn10_pt_olaesp`. Limitações:
- WakeNet10 faz **apenas detecção da palavra de ativação**; reconhecimento de comandos (MultiNet) só existe para chinês e inglês.
- TTS da Espressif é só chinês.

**Decisão:** usar wake word local (privacidade e resposta rápida) **e** botão push-to-talk como fallback garantido. Se a palavra PT não funcionar bem no ambiente, o botão vira o caminho principal e a wake word fica como "extra".

### 11.2 ASR (no PC)
| Opção | Modelo | Tamanho | Qualidade PT | Onde roda |
|-------|--------|---------|--------------|-----------|
| Vosk | small PT | 31 MB | fraca (WER alto) | PC/offline |
| Vosk | big PT | ~1,6 GB | melhor, ainda limitada | PC/offline |
| Whisper.cpp | tiny/base/small/medium | 39 MB–1,55 GB | boa a ótima | PC/offline |
| OpenAI API | whisper-1 / gpt-transcribe | nuvem | ótima | pago |

- Vosk modelos: https://alphacephei.com/vosk/models.html `[Confirmado]` — small PT 31 MB com WER alto (68,92 coraa dev / 32,60 cv test); modelo grande ~1,6 GB.
- Whisper benchmark secundário (Cendar Labs, 2026-08-19): https://cendarlab.com/blog/whisper-v3-large-vs-medium-vs-small-benchmark-portugues `[Secundário]` — em i5-1035G1/16 GB, CPU: `small` Q5_1 244 MB, ~950 MB RAM, 3,8% WER, ~1.150 ms; `medium` 769 MB, 2,1 GB, 2,9%, ~2.400 ms; `large-v3` 1,55 GB, 3,8 GB, 2,1%, ~3.800 ms.
- OpenAI (preços oficiais, https://developers.openai.com/api/docs/pricing) `[Confirmado]`: `whisper-1` US$ 0,006/min (depreciado, desliga 26/02/2027); `gpt-transcribe` US$ 0,0045/min; `gpt-live-transcribe` US$ 0,017/min.

**Recomendação:** começar com **Whisper.cpp `small` PT** local (bom equilíbrio CPU/qualidade); oferecer API como opção de nuvem. Vosk só como reserva de baixo consumo.

### 11.3 TTS (no PC ou nuvem)
- **Piper PT-BR** local: `vits-piper-pt_BR-cadu-medium`, 22.050 Hz, via sherpa-onnx — https://k2-fsa.github.io/sherpa/onnx/tts/all/Portuguese/vits-piper-pt_BR-cadu-medium.html `[Confirmado]`. Gratuito, offline, latência baixa.
- **OpenAI TTS** (nuvem, pago): `gpt-4o-mini-tts` US$ 0,60 in/US$ 12 out por 1M tokens; `tts-1` US$ 15/1M caracteres; `tts-1-hd` US$ 30/1M caracteres. https://developers.openai.com/api/docs/pricing `[Confirmado]`
- **Recomendação:** Piper local por padrão (privacidade e custo zero); TTS nuvem só se a qualidade local decepcionar.

### 11.4 Pipeline sugerido
Áudio I2S → VAD simples (energia) → fim de fala → WebSocket → ASR → texto → LLM → JSON de ação → validação → execução → TTS → áudio de volta → ESP32 toca e anima.

---

## 12. Software

### 12.1 Firmware (ESP32-S3)
- Framework: ESP-IDF (ou Arduino-ESP32 para protótipo rápido).
- Bibliotecas prováveis: driver I2S nativo, `esp-sr` (WakeNet), `lvgl` ou `TFT_eSPI`/`LovyanGFX` para a tela, cliente WebSocket.
- Responsabilidades: captura, wake word/PTT, envio de áudio, recepção de áudio/estado, animação, gestão de energia.
- **Não** contém chaves de API nem lógica de execução.

### 12.2 Ponte no PC (Python)
- WebSocket server (ex.: `websockets`), fila de áudio, VAD.
- ASR: `whisper.cpp` (binding ou subprocesso) ou API.
- Orquestrador: monta prompt com **lista de ferramentas** (abrir app, criar pasta, etc.), chama LLM, valida JSON.
- Executor: `pywinauto` (backends `win32`/`uia`) e `Start-Process` para apps; operações de arquivo com caminhos validados.
- TTS: Piper.
- Configuração: allowlist de apps/ações, limites, logs.
- **Automação no Windows** `[Confirmado]`:
  - pywinauto: https://pywinauto.readthedocs.io/en/latest/getting_started.html — backend `uia` para WinForms/WPF/Store/Qt5/browsers; Chrome exige `--force-renderer-accessibility`; fallback mouse/teclado.
  - `Start-Process`: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/start-process — abre apps/documentos; usar com dados confiáveis (aviso oficial sobre `-FilePath`/`-WorkingDirectory` com entrada não confiável).
- **Portabilidade:** macOS usaria AppleScript/Accessibility; Linux usaria xdotool/DBus/AT-SPI. O MVP é Windows; documentar as diferenças.

### 12.3 LLM
- Claude (Anthropic): https://platform.claude.com/docs/en/about-claude/pricing — Sonnet 5.5 US$ 2 in/US$ 10 out por MTok; cache hit US$ 0,10. `[Confirmado]`
- Gemini: https://ai.google.dev/gemini-api/docs/pricing — Gemini 4 Argon US$ 2/US$ 10 até 30/11/2026, US$ 4/US$ 20 a partir de 01/12/2026; sem free tier. `[Confirmado]`
- Estratégia: função de "planejador" que devolve JSON estrito; temperatura baixa; timeout e fallback para resposta "não entendi".

---

## 13. Segurança e privacidade

Princípios:

1. **Sem shell por voz.** O LLM só escolhe entre ferramentas declaradas. Nada de `cmd.exe`/`powershell -c` livre.
2. **Allowlist.** Lista explícita de apps e operações permitidas; caminhos normalizados e confinados a pastas definidas.
3. **Confirmação em camadas.**
   - Baixo risco (abrir app, timer): executa direto.
   - Médio risco (criar/renomear arquivos): confirma na tela/botão.
   - Alto risco (apagar, enviar mensagem, mexer em config): confirmação explícita por voz + botão.
4. **Chaves no cofre do Windows.** Usar DPAPI (`System.Security.Cryptography.ProtectedData`) ou Credential Manager; **nunca** gravar chave no ESP32 nem em texto plano. `[Confirmado — APIs documentadas pela Microsoft]`
5. **Privacidade de áudio.** Padrão local (Whisper.cpp/Piper). Nuvem é opt-in e sinalizada na tela.
6. **Botão de mute físico** que corta o microfone em hardware.
7. **UAC.** A ponte roda como usuário comum; ações que exigem elevação mostram o prompt padrão do Windows (consent/credential) — não tentar burlar. Referência: https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works `[Confirmado]`
8. **Auditoria.** Log local de ações executadas (sem gravar áudio por padrão).

Riscos de segurança residuais: prompt injection via conteúdo lido da tela/navegador; por isso o modelo **propõe** e a ponte **valida** — nunca o contrário.

---

## 14. Consumo, energia e autonomia

Estimativas `[Estimativa]` (medir na prática é obrigatório):

| Estado | Corrente aprox. |
|--------|-----------------|
| Deep sleep (sem escuta) | dezenas de µA |
| Ocioso com Wi-Fi conectado + tela ligada | 80–120 mA |
| Escutando/streaming | 120–200 mA |
| Falando (picos do amp) | até ~650 mA |
| Backlight da tela | 20–90 mA |

Cenário de uso intermitente (média ~150–200 mA):
- **Bancada, 1200 mAh:** ~6 h no otimista e ~3–4 h no conservador.
- **Produto, ~800 mAh:** ~4 h no otimista e ~2,5 h no conservador.

Conclusões:
- Escuta contínua + Wi-Fi não é compatível com "um dia inteiro" nessas baterias.
- Mitigações: dock com carga, deep sleep entre comandos, wake word de baixo consumo, tela apaga rápido, bateria maior (ex.: 2500 mAh) se o gabinete permitir.
- **Pendente:** medir consumo real da bancada (DevKitC-1 + display + Wi-Fi) e do produto (XIAO + GC9A01).

---

## 15. Dimensões, mecânica e direção de design

### 15.1 Restrições físicas

**Produto compacto:**
- Puck Ø 60 × 22 mm (D6), parede 2,0 mm (tampas 1,5 mm), interno ~56 mm.
- XIAO ESP32S3 21×17,8×5,0 mm.
- GC9A01 1,28" redonda; PCB do módulo ~39–40 mm ou 40×40 mm (confirmar).
- LiPo 603040 6×30×40 mm (~800 mAh), com folga para inchaço.
- Carregador integrado da XIAO; sem módulo extra.

**Bancada:**
- Display ST7789V 31,5×39,0 mm (ativo 27,972×32,634 mm).
- LiPo 603450 6×34×50 mm, externa.
- DevKitC-1 ~62,74×25,40 mm (validar).
- Breakouts de mic/amp (~14×14 mm e ~19×18 mm).

Um corpo de bancada de **~80–100 mm de altura, 50–60 mm de largura e 25–35 mm de espessura** ainda é uma estimativa; o produto compacto segue o puck. Toda cota de fabricação deve vir de `hardware/mecanica/DIMENSOES.md`. `[Estimativa]`

### 15.2 Direção visual (para o briefing de concept art)
- Bichinho original, não antropomórfico demais; formas arredondadas, materiais macios.
- Olhos expressivos na tela; corpo com uma "barriga" que abriga bateria.
- Paleta quente e acolhedora, com um acento de cor para estados (ouvindo = azul, pensando = âmbar, erro = vermelho).
- Sem qualquer semelhança com personagens existentes.

---

## 16. Orçamento (3 cenários)

> Valores aproximados, dez/2026, sem frete. Preços do Mercado Livre são voláteis.

### 16.1 Mínimo (prova de conceito de bancada)
| Item | R$ |
|------|----|
| ESP32-S3-DevKitC-1 | 67 |
| Display 1.69" | 60 |
| INMP441 | 28 |
| MAX98357A | 25 |
| Speaker 8 Ω | 20 |
| TP4056 + bateria | 65 |
| Botões/passivos/jumpers | 25 |
| **Total** | **~290–330** |

### 16.2 Recomendado (protótipo de bancada apresentável)
Acrescenta PCB/protoboard melhor, USB-C, IMU opcional, acabamento: **~R$ 600–900**.

### 16.3 Avançado (BOX-3 + extras)
BOX-3 importado (~R$ 500–560) + bateria 18650 + dock + sensores: **~R$ 1.000–1.300** `[Secundário]`.

### 16.4 Custos recorrentes (se usar nuvem)
- ASR OpenAI: ~US$ 0,005–0,017/min.
- LLM: depende do modelo; Sonnet 5.5 US$ 2/US$ 10 por MTok.
- Exemplo: 30 comandos/dia de 5 s ≈ 2,5 min/dia ≈ 75 min/mês ≈ **US$ 0,35–1,30/mês** só de ASR; LLM varia. `[Estimativa]`
- Alternativa **custo zero recorrente:** Whisper.cpp + Piper + LLM local (se o PC aguentar) ou modo "só comandos".

---

## 17. Riscos, limitações e roadmap

### 17.1 Riscos
| Risco | Impacto | Mitigação |
|-------|---------|-----------|
| Wake word PT imprecisa | Alto | botão PTT como principal; testar `wn10_pt_olaesp` |
| ASR PT fraco (Vosk) | Alto | Whisper.cpp small/medium |
| Autonomia curta | Médio | dock, deep sleep, bateria maior |
| Latência alta | Médio | ASR/TTS local; streaming |
| Prompt injection | Alto | validação na ponte; allowlist; confirmação |
| Preços/estoque voláteis | Médio | comprar por BOM com folga; fontes alternativas |
| Complexidade de integração Windows | Médio | começar por "abrir app" e "timer" |

### 17.2 Roadmap sugerido

> **Gate antes de fabricar/energizar o produto:** revisão do esquema e proteções,
> mockup/encaixe Ø 60 × 22 mm, medição das peças e aprovação do teste online.

1. **Fase 0 — Bancada:** DevKitC-1 + mic + amp + tela; loop de gravar e tocar.
2. **Fase 1 — Ponte:** WebSocket + Whisper.cpp + Piper; comando "abre o navegador".
3. **Fase 2 — Confirmação e allowlist**; estados na tela.
4. **Fase 3 — Wake word PT + personalidade/expressões.**
5. **Fase 4 — Mecânica/gabinete** (briefing 3D), mockup Ø 60 × 22 mm e bateria 603040.
6. **Fase 5 — Testes de uso** e ajuste de autonomia.

---

## Briefing 1 — Concept art (Gemini / Nano Banana 3)

**Objetivo:** gerar painel de concept art de um pet digital original chamado DeskMind.

**Prompt (PT):**
> Concept art de um pequeno bichinho digital de mesa, corpo em formato de puck arredondado com cerca de 58 mm de diâmetro e 20 mm de espessura, em plástico macio fosco, com uma tela redonda de 1,28 polegada no rosto exibindo olhos expressivos e simples. Cores quentes e acolhedoras (creme, terracota suave) com um detalhe de cor que muda conforme o estado (azul = ouvindo, âmbar = pensando). Sem câmeras, sem antenas externas, sem marca. Estilo de prancha de design industrial: vista frontal, lateral, três quartos e detalhe dos olhos. Iluminação de estúdio suave, fundo neutro claro. Original, fofo, minimalista, não antropomórfico demais.

**Variações a pedir:** (a) expressões: neutro, feliz, pensando, confuso; (b) paletas alternativas; (c) vista explodida com bateria e speaker; (d) silhueta para teste de reconhecimento.

**Restrições:** não imitar Muse Charm nem personagens existentes; sem texto/logo; manter coerência com as dimensões da Seção 15.

---

## Briefing 2 — Modelagem 3D (Claude / Blender)

**Objetivo:** modelar o corpo do DeskMind para impressão 3D/protótipo, a partir do concept aprovado.

**Entregáveis:**
- Corpo em duas peças (frente/traseira) com encaixe por pressão e parafusos.
- Berços internos do produto: XIAO ESP32S3 (~21×17,8×5,0 mm), módulo GC9A01 1,28" (~39–40 mm, confirmar), LiPo 603040 (6×30×40 mm), speaker, mic e amp. O carregador está na XIAO; não prever módulo separado.
- Abertura para USB-C, botões, grade do speaker e janela redonda da tela.
- Espessura de parede 2–3 mm; tolerâncias de 0,2–0,4 mm para impressão FDM.

**Requisitos técnicos:**
- Unidades em mm; origem no centro da base.
- Manter a área ativa redonda da GC9A01 visível, com moldura mínima.
- Prever ventilação e acesso ao botão de reset.
- Exportar STEP + STL; nomear coleções (corpo, tampa, insertos).

**Checklist de validação:**
- [ ] Todas as peças cabem sem interferência.
- [ ] USB-C acessível com cabo plugado.
- [ ] Bateria removível/substituível.
- [ ] Speaker com volume acústico adequado.
- [ ] Peso e centro de gravidade estáveis na mesa.

**Restrição:** design original; não reproduzir gabinetes de produtos comerciais.

---

## Referências

1. Meta — Muse Charm (anúncio oficial, dez/2026): https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/amp/
2. Espressif — ESP32-S3-WROOM-1 datasheet v1.8: https://documentation.espressif.com/esp32-s3_wroom-1_wroom-1u_datasheet_en.pdf
3. Espressif — ESP32-S3-DevKitC-1: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/
4. Espressif — ESP32-S3-BOX-3: https://docs.espressif.com/projects/esp-board-manager/en/latest/references/boards/esp32_s3_box_3.html
5. Espressif — ESP-SR (WakeNet10, PT): https://github.com/espressif/esp-sr
6. Vosk models: https://alphacephei.com/vosk/models.html
7. Whisper PT-BR benchmark (secundário): https://cendarlab.com/blog/whisper-v3-large-vs-medium-vs-small-benchmark-portugues
8. OpenAI pricing: https://developers.openai.com/api/docs/pricing
9. Anthropic pricing: https://platform.claude.com/docs/en/about-claude/pricing
10. Google Gemini pricing: https://ai.google.dev/gemini-api/docs/pricing
11. pywinauto: https://pywinauto.readthedocs.io/en/latest/getting_started.html
12. Microsoft — Start-Process: https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/start-process
13. Microsoft — UAC: https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works
14. Microsoft — DPAPI ProtectedData: https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.protecteddata
15. Waveshare 1.69" LCD: https://www.waveshare.com/wiki/1.69inch_LCD_Module
16. TDK INMP441: https://product.tdk.com/system/files/dam/doc/product/sw_piezo/mic/mems-mic/data_sheet/inmp441.pdf
17. Analog Devices MAX98357A: https://www.analog.com/media/en/technical-documentation/data-sheets/max98357a-max98357b.pdf
18. TP4056 datasheet (LCSC): https://datasheet.lcsc.com/datasheet/pdf/8dab8c6c0b394b645fc6ee886a44f3c7.pdf?productCode=C21713961
19. Piper PT-BR (sherpa-onnx): https://k2-fsa.github.io/sherpa/onnx/tts/all/Portuguese/vits-piper-pt_BR-cadu-medium.html
20. Chesney, T.; Lawson, S. (2007). The illusion of love. *Interaction Studies* 8(2). DOI 10.1075/is.8.2.09che
21. Octavia, D.; Nugraha, A. (2024). *Journal of Office Administration: Education and Practice* 4(1):10–23. DOI 10.26740/joaep.v4n1.p10-23
22. Preço DevKitC-1 (ML): https://lista.mercadolivre.com.br/esp32-s3-devkitc-1
23. Bateria 603450 1200 mAh (ML): https://www.mercadolivre.com.br/603450-37v-com-3-fios-1200mah-6mm-x-34mm-x-50mm/up/MLBU599331938

---

## Pendências e perguntas para o time

1. Windows é realmente a única plataforma-alvo do MVP? (afeta toda a ponte)
2. Qual a palavra de ativação desejada em PT e ela é detectável pelo WakeNet10 atual?
3. Autonomia aceitável: 3–4 h com recarga no dock, ou priorizar bateria maior?
4. Orçamento-teto por unidade para decidir entre DevKitC-1 e BOX-3.
5. Podemos medir consumo real na bancada antes de fechar a mecânica?
6. A nuvem (ASR/LLM) é aceitável por padrão ou o produto deve ser 100% local?
7. Confirmar dimensões exatas do DevKitC-1 e do BOX-3 a partir dos PDFs oficiais antes do CAD.
