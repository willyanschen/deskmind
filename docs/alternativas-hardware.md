---
title: "DeskMind — Alternativas de hardware"
aliases:
  - Alternativas de hardware
tags:
  - deskmind
  - hardware
  - alternativas
projeto: DeskMind
status: rascunho
atualizado: 2026-12-14
fontes:
  - docs/auditoria-hardware.md
  - docs/encaixe-eletronico-3d.md
---

# DeskMind — Alternativas de hardware

> **Atualização 2026-12-14:** o puck Ø60×22 foi aprovado pelo usuário (D6) e o layout passou
> para a v0.2 (som lateral, cotas de datasheet/STEP/varejo). Onde este texto citar Ø58×20,
> interno 53 mm ou layout v0.1, vale `hardware/mecanica/PROJETO-CARCACA.md` e `DIMENSOES.md`.
> O corpo abaixo é o registro da análise original e não foi reescrito.

Para cada problema de [[auditoria-hardware]] e de [[encaixe-eletronico-3d]]: 2–3 opções,
prós/contras, impacto e recomendação. **Preços não foram cotados**: marcados `TBD`; o
projeto exige cotação datada antes de comprar. Dimensões de terceiros vêm de páginas de
loja/fabricante lidas por busca na web (`[web]`) e precisam ser confirmadas no desenho do
fabricante ou com paquímetro.

## P-01 — Antena FPC da XIAO (A-01)

| Opção | Como | Prós | Contras | Impacto |
|---|---|---|---|---|
| **A. Antena U.FL alternativa** | Manter a XIAO e trocar a antena por outra que cumpra as especificações elétricas do datasheet e use U.FL/MHF1 `[XIAO p.70, §6.4.5]` | Zero mudança de placa e de firmware; testa o RF no mockup | Modelo e dimensões `TBD`; ainda precisa ficar longe de bateria e tela; qualquer antena exige teste de RF | Altura/área `TBD` |
| **B. PCB própria com ESP32-S3-MINI-1** | Módulo 15,4 × 20,5 × 2,4 mm com antena PCB integrada `[web: Espressif]` | Sem FPC (−655 mm²); altura 2,4 mm contra 5,0 | Exige PCB, carregador (BQ24074/MCP73831 arquivados), regulador, USB-C, strapping; keep-out de antena do módulo `TBD` (datasheet não lido) | Esforço alto; custo `TBD` |
| **C. Puck maior (Ø66–68)** | Já previsto em D3 para a 603450 `[DECISOES D3]` | Mais borda livre para a antena; permite a 603450 (3–6 h) | Disco interno de ~2 920–3 120 mm² (D interno 61–63) ainda < soma de áreas com 603450 (~3 385); portabilidade pior | +10 mm em Ø |

**Recomendação:** A para o mockup, com teste de RF (RSSI/alcance) e antena **na borda** do
puck, no lado oposto da bateria; B só se o teste falhar. C não resolve sozinho o
empilhamento (ver P-02).

## P-02 — O conjunto não cabe em Ø53 × 15 (A-02)

Dados-base de [[encaixe-eletronico-3d]]: bateria 603040 ocupa 54% do disco; só empilhando.

| Opção | Efeito | Prós | Contras | Impacto |
|---|---|---|---|---|
| **A. Bateria menor 503035** (5 × 30 × 35, ~500 mAh) `[web: PKCell/Mouser]` | Diagonal 46,1 mm (D3: 47,1 ≤ 53); segmentos do comprimento sobem de 6,0 para 8,5 mm úteis; −1,0 mm de altura | Folga de 5,9 mm no diâmetro; mais ar para a antena | Autonomia ~1,5–2,3 h `[Estimativa: 500 mAh ÷ 150–200 mA × 0,6–0,7]` contra 2,4–3,7 h hoje | Autonomia −35% |
| **B. Speaker e amp no dock** | Tira 314 + 342 mm² e 4,0 mm do puck | Resolve a pilha | Puck mudo quando fora do dock; contradiz "portátil"; 2 contatos de speaker no pogo | Contradiz D5 prioridade |
| **C. Amp em CI nu na PCB principal** (TQFN 3 × 3) | Remove o breakout de 19 × 18 | Cabe nos segmentos; −342 mm² | Exige PCB própria, layout do amp e testes de EMI | Combina com P-01 B |
| **D. Speaker mínimo 20 × 14 × 3,5** (Soberton SP-2014F, 8 Ω, 1 W) `[web: DigiKey]` | Cabe ao lado da XIAO; −0,5 mm vs Ø20 × 4 | Alinha o 1 W real do amp (0,77–0,93 W) | 900 Hz–20 kHz: voz grave perde corpo; volume traseiro `TBD` | Qualidade acústica |
| **E. Puck mais alto (22–24 mm)** | +2–4 mm de pilha | Acomoda tela com `td` > 2,0 | Perde "puck baixo"; muda dock e abertura da tela | Estética |

**Recomendação:** **D + C** (speaker oval e amp nu) mantendo a 603040, após medir `td`. Se
`td` > 2,0 mm, **E** (+2 mm) é o ajuste de menor impacto. Reservar A para o caso de
a antena (P-01) exigir mais espaço lateral. Rejeitar B enquanto a portabilidade for
requisito.

## P-08 — Placa integrada Waveshare ESP32-S3-LCD-1.28 no lugar de XIAO + módulo de tela (2026-12-14)

Candidata levantada a pedido do usuário ("se houver opção melhor com custo ok, implemente").

| Item | Dado | Fonte |
|---|---|---|
| Formato | **Redonda, R = 18,25 (Ø36,5)**; USB-C sai 5,48 mm do círculo (largura 18,37; conector 12,81); furos dos headers a 27,00 | Desenho de dimensões da wiki Waveshare (imagem lida) |
| Tela | GC9A01A, Ø32,4 ativo, 240×240, na mesma placa | wiki Waveshare |
| MCU | ESP32-S3R2 (2 MB PSRAM) + 16 MB flash | wiki Waveshare |
| Energia | Carregador **ETA6096**, conector **MX1.25** de 2 pinos para LiPo; medição de bateria em GPIO1 (esquema V1.1: 200k/100k; revisão antiga: 100k/100k). Corrente **500 mA com R3 = 360 kΩ (V1.1)** ou 1 A com R3 = 160 kΩ (revisão antiga), ajustável trocando o resistor | wiki Waveshare |
| Antena | **Cerâmica 2,4 GHz na placa** (sem FPC/U.FL); a Waveshare pede não cobrir a área | wiki Waveshare |
| IMU | QMI8658 (I²C GPIO6/7, INT GPIO47/48) | wiki e esquema |
| GPIO | Em uso: LCD 8, 9, 10, 11, 12, 40; IMU 6, 7, 47, 48; bateria 1; BOOT 0; USB 19/20. **Livres nos headers (pelo esquema):** 2, 3, 4, 5, 13–18, 21, 33–39, 41, 42, 45, 46 | Esquema oficial (PDF) |

**Prós:** elimina a XIAO, o módulo de tela, o FPC de 37,4 mm e a solda nos pads BAT± (A-01, A-04, A-05); traz conector de bateria, IMU (detectar puck em pé ou deitado) e GPIO de sobra para I²S do mic e do amp e os 2 botões; menos fios entre tela e MCU.

**Contras e lacunas (não resolvidas):**
- **Espessura total da placa com tela e headers: não achei** (a wiki só dá o contorno). Cota máxima derivada da pilha: 19,0 − 6,5 (bateria) − 3,0 (amp atrás da bateria) − 4 × 0,5 (folgas) = **7,5 mm** (11,0 mm só se o amp saísse da pilha).
- **Corrente de carga depende da revisão da placa:** V1.1 = 500 mA (R3 = 360 kΩ, 0,63 C, aceitável); revisão antiga = 1 A (R3 = 160 kΩ, 1,25 C, alta para a 603040). Ler o R3 na placa que chegar.
- Antena cerâmica perto da borda inferior, com bateria atrás: o risco de RF não some, só muda de lugar. Precisa do mesmo teste.
- Preço no Brasil e frete/imposto: não levantei (preços abaixo em US$, de listagens consultadas em 2026-12-14, voláteis).
- Muda D1, D2 e D4; o BOOT/RESET da XIAO e o recorte USB-C (5,48 mm de saliência) mudam.
- Placa de bancada de 36,5 mm com headers 1,27 mm; os fios do mic e do amp iriam num header fêmea, mais volumoso que a XIAO.

**Veredito (análise):** é a melhor opção encontrada e, **se a espessura total couber em 7,5 mm e o resistor de carga puder ser trocado**, deve substituir a XIAO. **Adotada em 2026-12-14 a pedido do usuário** (D1, D2, D4 em `hardware/DECISOES.md`), com as lacunas acima como pendências.

### Custo: o que a troca muda (US$, sem frete nem imposto, listagens de 2026-12-14)

| Item | Atual (XIAO + módulo de tela) | Candidata |
|---|---|---|
| MCU + carregador + antena | XIAO ESP32S3 **US$ 7,49** (1 un.; 6,50 em 10+) [Hackster](https://hackster.io/products/buy/104696) | — |
| Tela 1,28" GC9A01 | módulo Waveshare **US$ 12,53 (LCSC) a 14,99 (Switch Science)**; outros varejos 10,80–21,41 | — |
| Placa integrada | — | Waveshare ESP32-S3-LCD-1.28 **US$ 15,99** [Waveshare](https://waveshare.com/ESP32-S3-LCD-1.28.htm) |
| **Subtotal** | **≈ US$ 20,0 a 22,5** | **US$ 15,99** (inclui IMU, conector de bateria e carregador) |

Economia estimada: **≈ US$ 4 a 6** por unidade. A BOM do produto compacto (mic, amp, alto-falante,
603040, botões) **nunca foi cotada** neste projeto; só a BOM de bancada tem preço (R$ 290–330 mínima,
R$ 430–620 em componentes, `docs/RELATORIO-PESQUISA.md` §16). A comparação acima é só dos itens que mudam.

### Outras peças (mesma pergunta)

| Peça | Há opção melhor? | Evidência |
|---|---|---|
| Mic | **Sim, já adotada:** flex TDK EV_ICS-43434-FX, cabeça ~6,2 × 3,5, no lugar do breakout Adafruit 16,5 × 12,7 | TDK AN-000088 |
| Amp MAX98357A | Não encontrei breakout menor que o Adafruit 19,4 × 17,8 × 3,0; CI nu (TQFN 3 × 3) só com PCB própria (P-02 C) | busca web |
| Alto-falante | Mantido SP-1511S-2 (15 × 11 × 2,85); não encontrei melhor que cubra voz com essa espessura | DigiKey/Soberton |
| Bateria | Mantida 603040; sem datasheet; alternativas menores (503035) perdem autonomia | busca web |
| Botões | B3F-1000 serve; nada a trocar | Omron |

Fonte principal: <https://docs.waveshare.com/ESP32-S3-LCD-1.28> e esquema <https://files.waveshare.com/wiki/ESP32-S3-LCD-1.28/Esp32-s3-lcd-.128-sch.pdf>.

## P-03 — Taxa de amostragem do I2S compartilhado (A-03)

| Opção | Como | Prós | Contras |
|---|---|---|---|
| **A. Reamostrar TTS 22,05 → 16 kHz na ponte** | Piper → resample → PCM16 16 kHz | Mic em modo baixo consumo (230 µA contra 490 µA); sem hardware novo; mesmo formato do canal ESP→PC | Perda de banda acima de 8 kHz (aceitável para voz) |
| **B. Barramento a 48 kHz** | Mic em alta performance (23–51,6 kHz); amp na faixa 30,4–50,4 kHz | Qualidade maior | Mic gasta o dobro; tráfego Wi-Fi 3×; reamostrar o ASR |
| **C. Barramentos separados** | I2S RX e TX independentes | Taxas independentes | Precisa de 2 GPIO (não há folga no mapa) |

**Recomendação:** **A**. Registrar em `05-software.tex` e na especificação da ponte.

## P-04 — Bateria sem conector e sem proteção de polaridade (A-04)

| Opção | Prós | Contras |
|---|---|---|
| **A. Fio soldado + JST-PH keyed no volume** | Barato; troca fácil | Ocupa o segmento de 6,0 mm; alívio de tensão obrigatório |
| **B. Bateria com PCM e fios soldados direto, sem conector** | Mínimo volume | Troca exige solda |
| **C. P-MOSFET de inversão em série** | Protege o PMIC | Queda e volume extra (A-11) |

**Recomendação:** **A** (chicote com chave mecânica e pads com marcação), sem P-MOSFET
no MVP, já que a bateria é trocada só por quem monta.

## P-05 — Orçamento de GPIO: CS fixo, RST por RC, backlight fixo

O mapa fecha com 10 GPIOs (D2 reservado); isso funciona, mas é frágil. **A. XIAO
ESP32S3 Plus:** mesma dimensão (21,0 × 17,8 × 5,0 mm) `[Datasheet p.81]`; pads
castelados extras de 1,27 mm de passo exigem solda precisa e footprint próprio
`[Datasheet p.81]`; contagem de GPIOs extras: ≈ 9 `[web: Pi Hut, conferir tabela]`.
**B. Expansor I²C:** dimensão e custo `TBD`. **C. Manter o mapa** e aceitar backlight fixo.
**Recomendação:** C no MVP; A só se o brilho variável virar requisito.

## P-06 — Módulo GC9A01 (A-05)

| Opção | Dimensões `[web]` | Prós | Contras |
|---|---|---|---|
| **A. Waveshare 1,28" sem toque** | 40,4 × 37,5 mm; Φ37,5; ativo Φ32,4 | Cabe em Ø53; espessura `TBD` | Ficha da loja, não o desenho oficial |
| **B. Waveshare com toque (CST816S)** | 39,89 × 38,5; Φ38,5 | Toque; cabe | Mais fios/GPIO (I²C + INT) — não há folga |
| **C. Módulo genérico de terceiros** | 38 × 45,5 × 4,5 (uma ficha) | Barato | Diagonal 59,3 mm não cabe |

**Recomendação:** **A**, **medindo o módulo comprado** antes do mockup e registrando
espessura e posição do FPC.

## P-07 — `SD_MODE` e mute (A-08)

**A. `SD_MODE` direto em 3V3** (modo esquerdo; ~3,3 V contra B2 máx. 1,5 V): mais
simples e com margem. **B. GPIO do ESP32** para mute por firmware: não há GPIO livre
(D2 é strapping). **C. Transistor/load switch no VDD do amp:** mute de hardware sem
GPIO. **Recomendação:** A no MVP; C se quiser mute garantido.

## Sequência de decisão sugerida

1. Medir `td`, a 603040 e escolher o speaker.
2. Mockup de papelão Ø58 × 20 com antena FPC, tela, speaker, XIAO e bateria reais.
3. Teste de RF no mockup (P-01 A). Se falhar → P-01 B.
4. Se a pilha passar de 15 mm → P-02 E; só depois P-02 A.
5. Resolver P-03 (reamostragem) no firmware/ponte.

## Fontes externas citadas (conferir antes de decidir)

- Waveshare 1,28" LCD: <https://www.waveshare.com/1.28inch-LCD-Module.htm>
- SparkFun mini speaker 1 W 8 Ω Ø20 × 4: <https://sparkfun.com/products/26553>
- Soberton SP-2014F 20 × 14 × 3,5 mm: <https://www.digikey.ca/en/products/detail/soberton-inc/SP-2014F/21556000>
- LiPo 503035 (PKCell, via Mouser): <https://www.mouser.com/datasheet/2/737/C1854%20PKCell%20Datasheet%20Li-Polymer%203.-932805.pdf>
- ESP32-S3-MINI-1: <https://www.espressif.com/sites/default/files/documentation/esp32-s3-mini-1_mini-1u_datasheet_en.pdf>
- XIAO ESP32S3 Plus (varejo): <https://thepihut.com/products/seeed-xiao-esp32s3-plus>

### P-08 — Onde comprar em reais (2026-12-14)

- **Anúncio candidato:** AliExpress Brasil, `https://pt.aliexpress.com/item/1005006505323273.html`, título "Placa de Desenvolvimento ESP32-S3 1.28 LCD"; as imagens do anúncio são fotos de produto da Waveshare (nome dos arquivos: "waveshare ESP32-S3 ... dual-core lx7 ... GC9A01").
- **Preço:** os parâmetros do link que o usuário enviou indicam **R$ 115,68 (preço cheio) e R$ 102,13 (promoção)**, equivalentes a US$ 18,53 e 16,36. **Não confirmei esses valores na página** (ela é carregada por script) nem o frete.
- **Não confirmado no anúncio:** se é a versão **sem touch** (a pedida) ou a Touch; as fotos de frente são iguais. O preço em dólar (≈ 16) se parece com o da sem touch (15,99), e a Touch custa US$ 21,99 na Waveshare, mas isso é inferência. Conferir o nome da variante no carrinho.
- **Sem cota:** as quatro imagens são fotos, sem desenho de dimensões nem espessura. Foto não é escala (regra do projeto).

