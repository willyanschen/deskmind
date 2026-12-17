---
title: "DeskMind — Auditoria de hardware"
aliases:
  - Auditoria de hardware
tags:
  - deskmind
  - hardware
  - auditoria
projeto: DeskMind
status: rascunho
atualizado: 2026-12-14
fontes:
  - hardware/datasheets/placas/xiao-esp32s3.pdf
  - hardware/datasheets/amplificadores/max98357a.pdf
  - hardware/datasheets/microfones/ics-43434.pdf
  - hardware/DECISOES.md
  - hardware/esquema/ESQUEMA.md
  - hardware/mecanica/DIMENSOES.md
---

# DeskMind — Auditoria de hardware (produto compacto)

> **Atualização 2026-12-14:** o puck Ø60×22 foi aprovado pelo usuário (D6) e o layout passou
> para a v0.2 (som lateral, cotas de datasheet/STEP/varejo). Onde este texto citar Ø58×20,
> interno 53 mm ou layout v0.1, vale `hardware/mecanica/PROJETO-CARCACA.md` e `DIMENSOES.md`.
> O corpo abaixo é o registro da análise original e não foi reescrito.

Escopo: energia, pin map, proteções, áudio e geometria do **produto** (XIAO ESP32S3,
GC9A01, ICS-43434, MAX98357A, LiPo 603040, puck Ø58×20). A bancada foi conferida só
quanto à consistência. Complementos: [[encaixe-eletronico-3d]] e
[[alternativas-hardware]]. Não duplica [[ESQUEMA]] nem [[DECISOES]]: só o delta.

**Legenda de origem:** `[Datasheet p.X]` = fonte oficial no acervo; `[Projeto]` =
afirmação de ESQUEMA/DECISOES/LaTeX; `[Análise]` = cálculo meu a partir de fontes;
`[Estimativa]`; `[TBD]` = falta dado, não inventado. Datasheets do acervo extraídos
com `pdftotext`; a numeração de página é a impressa no PDF.

## Resumo

| Sev. | Qtd | Itens |
|---|---|---|
| Bloqueador | 2 | A-01 antena FPC; A-02 espaço e pilha não fecham |
| Alto | 4 | A-03 taxa I2S × TTS; A-04 pads de bateria; A-05 módulo GC9A01; A-06 pilha térmica |
| Médio | 6 | A-07 a A-12 |
| Baixo | 5 | A-13 a A-17 |

O que **está certo** e foi confirmado: XIAO sem entrada em `3V3` (p. 44); carga
SGM40567 e power-path (p. 45); `BAT±` sem proteção de polaridade (p. 42); divisor de
bateria a 2,1 V máx.; 603040 passa na regra D3; strapping de D2/GPIO3 só vale com eFuse
queimado (p. 36); mapa de bancada sem GPIO reservado a flash/PSRAM.

## Bloqueadores

### A-01 — Antena FPC da XIAO não está no projeto e conflita com o puck
- **Fato `[Datasheet p.78, §7.5.3]`:** a XIAO usa antena FPC externa por U.FL:
  37,40 × 17,50 mm (±0,20), cabo 80 mm, raio de dobra ≥ 5 mm; não pode ser pressionada
  por bateria, tela ou outras peças.
- **Fato `[Datasheet p.86, §8.2.2]`:** a antena deve ficar "longe de metal, baterias,
  telas, motores"; perto da borda do gabinete ou região não metálica; se houver metal,
  validar por teste de RF no produto montado.
- **Projeto:** `DIMENSOES.md`, `ESQUEMA.md`, `DECISOES.md` e o LaTeX **não citam** a
  antena. Os 21 × 17,8 × 5,0 mm tratados como "a XIAO" excluem antena e cabo.
- **Análise:** a antena sozinha tem 654 mm² (30% do disco interno de 2 206 mm²) e
  precisa ficar afastada de exatamente as três peças que dominam o puck (bateria,
  tela, SoC com speaker).
- **Correção:** registrar antena e cabo em `DIMENSOES.md`; decidir posição (ver
  [[alternativas-hardware]], P-01); incluir teste de RF no gate do puck.

### A-02 — O conjunto não fecha com os dados atuais
- **Fato `[Projeto D6]`:** interno ~Ø53 × 15 mm, parede 2,5 mm.
- **Análise `[encaixe]`:** a 603040 (50,0 mm de diagonal) centrada deixa só quatro
  segmentos; o útil (com folga 0,5) é 11,0 mm de profundidade nos lados da largura e
  6,0 mm nos do comprimento. Nenhuma peça da lista cabe ali (XIAO tem lado mínimo
  17,8). Logo tudo, exceto a bateria, precisa empilhar.
- **Análise:** soma de footprints sem a tela = 2 884 mm² > 2 206 mm² do disco. Com a
  pilha de 3 camadas (tela + XIAO/speaker + bateria) a altura é `td + 13,0` mm;
  fecha em 15 mm só se a espessura da tela `td ≤ 2,0 mm`, **sem folga residual**.
  `td` é `TBD`.
- **Inconsistência `[Projeto docs/01 §Altura]`:** a conta de 11,6 mm usa "PCB 1,6 mm",
  mas a XIAO tem **5,0 mm** de altura `[Datasheet p.72, §7.1]` e o speaker foi deixado
  fora da pilha. Com 5,0 mm a mesma conta dá 15,0 mm.
- **Correção:** não congelar D6 até medir tela, speaker e antena; ver
  [[alternativas-hardware]], P-02.

## Alto

### A-03 — Taxa de amostragem do I2S compartilhado × TTS
- **Fato `[Datasheet MAX98357A p.6]`:** LRCLK só em 8, 16, 48 ou 96 kHz (faixas
  7,6–8,4 / 15,2–16,8 / 30,4–50,4 / 83,8–100,8 kHz); BCLK = 32/48/64 × LRCLK.
- **Fato `[Datasheet ICS-43434 p.1 e p.6]`:** modo baixo consumo 6,25–18,75 kHz; alto
  desempenho 23–51,6 kHz; SCK 0,4–3,3 MHz.
- **Projeto:** o protocolo usa PCM16 16 kHz `[05-software.tex]`; o TTS planejado
  (Piper `cadu-medium`) é **22,05 kHz** `[RELATORIO-PESQUISA.md:366]`.
- **Análise:** 22,05 kHz está fora das faixas do amp **e** fora das do mic; como BCLK/WS
  são compartilhados, mic e amp têm de rodar na mesma taxa. 16 kHz atende os dois.
  O documento não menciona reamostragem.
- **Correção:** reamostrar o TTS para 16 kHz na ponte (ver alternativas, P-03).

### A-04 — Pads `BAT±` sem conector e proteção de polaridade só "se possível"
- **Fato `[Datasheet p.80, Tab. 7-9]`:** BAT+/BAT− são pads na face inferior, cobre
  2,032 × 1,016 mm, centros (13,335; 10,160) e (13,335; 8,255).
- **Fato `[p.42]`:** polaridade invertida danifica o PMIC e possivelmente o SoC.
- **Projeto `[ESQUEMA §2, §5]`:** cita JST-PH 2,0 keyed e P-MOSFET "se possível".
- **Análise:** não há conector na placa; o JST-PH seria um fio soldado nos pads, com
  conector no volume interno. A proteção de polaridade é a única barreira contra dano
  permanente de ~R$ 70 de placa.
- **Correção:** tornar obrigatórios conector keyed + fio soldado com alívio de tensão;
  P-MOSFET opcional apenas se a bateria for trocável pelo usuário.

### A-05 — Dimensão do módulo GC9A01 ainda `TBD` (gate D1)
- **Fato `[Datasheet GC9A01]`:** é do controlador; não define o módulo.
- **Fonte secundária `[web, não oficial]`:** listagens da Waveshare dão módulo
  40,4 × 37,5 mm com contorno redondo Φ37,5 e área ativa Φ32,4; uma ficha de terceiros
  dá 38 × 45,5 × 4,5 mm. Ver [[alternativas-hardware]] para as URLs.
- **Análise:** Φ37,5 / 40,4 mm cabe em Ø53; 38 × 45,5 tem diagonal 59,3 mm e não cabe.
  Espessura: `TBD`. O módulo de 40 × 40 (diag. 56,6) citado em D1 também não cabe.
- **Correção:** adquirir/medir o módulo exato e registrar em `DIMENSOES.md`.

### A-06 — Pilha viola recomendações térmica e de RF do datasheet
- **Fato `[Datasheet p.89, §8.4.2]`:** evitar bateria, tela ou espuma diretamente
  sobre o SoC sem verificação térmica.
- **Análise:** qualquer pilha de 3 camadas coloca tela e/ou bateria sobre ou sob o
  SoC. A dissipação da carga é baixa (≈0,13 W a 100 mA `[Estimativa]`), mas Wi-Fi
  contínuo, backlight e amp elevam a temperatura.
- **Correção:** medir temperatura de carcaça em carga + uso (gate < 45 °C já existe em
  ESQUEMA §8); incluir o SoC no teste.

## Médio

| ID | Achado | Origem | Correção |
|---|---|---|---|
| A-07 | Corrente do amp: "pico ~650 mA" não aparece no datasheet extraído; bate com 5 V/4 Ω/3,2 W (≈0,71 A, `[Análise]`). No produto (3,7 V, 8 Ω) o datasheet dá Pout 0,77 W (THD 1%) / 0,93 W (THD 10%) `[p.5]`, ≈0,23–0,28 A médios `[Estimativa, η 90%]`. O "speaker 3 W" nunca será entregue. | Projeto × p.5 | Manter 650 mA só como margem; corrigir a citação; medir picos. |
| A-08 | `SD_MODE` = 3V3 via 100 kΩ forma divisor com o pull-down interno (92–108 kΩ): 1,53–1,77 V. O limiar B2 máx. é 1,5 V `[p.7; tabela de modos p.17]`. Funciona, mas com 0,03 V de margem no pior caso (3V3 = 3,2 V; Rpd = 92 kΩ). | ESQUEMA §5.5 | Ligar direto a 3V3 (modo esquerdo) ou via 0 Ω; mute por transistor/GPIO. |
| A-09 | Recomendação do ICS-43434 de pull-down no `SD` está como "opcional". | `[ICS-43434 p.12]` × ESQUEMA §5.4 | Tornar obrigatório (100 kΩ). |
| A-10 | USB-C: abertura recomendada 11,00 × 8,00 mm, 15,00 mm livres para o plugue, corpo 8,98 × 7,30, protrusão 1,80 mm `[p.77, Tab. 7-5]`; acesso a BOOT/RESET `[p.78]`. Nada disso está em `DIMENSOES.md`. | Datasheet | Registrar cotas e keep-out. |
| A-11 | PTC 1 A em série com `BAT+` alimenta XIAO + amp. Resistência do PTC (`TBD`) e do P-MOSFET somam queda nos picos do amp; ocupam volume não contabilizado. | ESQUEMA §2 | Escolher PTC/ MOSFET com Rds baixo; medir queda em pico. |
| A-12 | Carga "~100 mA, ~8 h" é estimativa do fabricante (Tab. 4-3: "Approximately 100… estimated") `[p.45]`. Uma listagem de varejo (Pi Hut, via busca) cita 50 mA; não verificado. A medição do datasheet (155,5 mA com carga − 51,8 mA sem carga) é coerente com ~100 mA `[p.42]`. | Datasheet | Medir; promessa "~8–16 h". |

## Baixo

| ID | Achado | Correção |
|---|---|---|
| A-13 | "D4" é decisão **e** pino (D4/GPIO5). O datasheet chama a entrada de `VBUS`; o ESQUEMA usa `5V`. | Padronizar nomes. |
| A-14 | DECISOES D2 diz "14 pinos"; ESQUEMA diz "11 GPIOs". Não conflitam (14 pads incluem 3V3/GND/VBUS) mas confunde. | Uma frase de esclarecimento. |
| A-15 | D5 aceita speaker "Ø20–36 mm"; com a 603040 centrada, só ≤ Ø20 (ou oval 20×14) cabe em qualquer camada. | Reduzir a faixa. |
| A-16 | Divisão de backlight: `BLK` = 3V3 via 33 Ω depende do módulo (alguns têm transistor/resistor). | Confirmar no módulo. |
| A-17 | UART0 em D6/D7 (GPIO43/44): hipótese, sem fonte local, de log de boot na linha do amp/DC. | Verificar com osciloscópio/saída serial. |

## Consistência bancada × produto

Conferido e **consistente**: o pin map da bancada (LaTeX × ESQUEMA §4) usa os mesmos
GPIOs; as cotas 603040/603450 e a diagonal 60,47 mm batem entre DIMENSOES, DECISOES,
`docs/01` e LaTeX; o D4 está igual em AGENTS, ESQUEMA, DECISOES e LaTeX. Divergências
encontradas: A-02 (conta de altura em `docs/01`), A-13/A-14 e a faixa de speaker (A-15).

## Pendências e limites desta auditoria

- Nenhuma medida física foi feita; tudo parte de datasheets e dos registros do projeto.
- Dimensões de módulos vêm de buscas na web (fonte secundária) e estão marcadas como tal.
- Não verifiquei o PDF do GC9A01 além de confirmar que é do controlador; o ICS-43434 foi
  lido só nas tabelas de modos, I2S e SD.
- Não foi feita revisão do LaTeX além de 04/06 e dos cabeçalhos de 05.
