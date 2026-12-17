# Lista de compras do DeskMind (produto compacto) — 2026-12-15

Montada a partir de `hardware/DECISOES.md`, `hardware/esquema/LIGACOES.md` e `hardware/mecanica/DIMENSOES.md`. **Sem preços** (não pesquisei nem inventei). Estados: **FIRME** (decidido e documentado), **CONFERIR** (comprar só depois de checar o ponto indicado), **ADIAR** (ainda não dá para comprar certo).

| # | Item | Qtd | Estado | O que conferir antes de pagar |
|---|---|---|---|---|
| 1 | Waveshare **ESP32-S3-LCD-1.28** (versão **sem touch**) | 1 | FIRME | Pedir a revisão V1.1 (R3 = 360 kΩ, carga 500 mA). Ver se vem **com ou sem headers soldados**: o modelo T=6,7 mm assume **sem** (com headers são 7,9 mm). Premissa NÃO verificada. |
| 2 | Bateria **LiPo 603040**, 3,7 V, 1 célula **com PCM** | 1 (ideal 2) | CONFERIR | Conjunto com PCM e fita **≤ 6,3 × 31 × 41 mm**; pedir ao vendedor o desenho/medida real **antes de comprar** (a foto que achei dá ~52 mm de comprimento e não cabe); comprar 2 para ter margem; plano B (célula 503035/502535) em `DECISOES.md`. **Busca do plano A (2026-12-16):** nenhum vendedor achado publica o desenho com as medidas máximas da 603040 incluindo o PCM; só listagens com medidas nominais (6,0 ou 5,8 × 30 × 40; capacidades de 600 a 800 mAh que variam entre vendedores): ampul.eu (800 mAh, "proteção integrada", versão de 2 e de 3 fios), Ufine (680 mAh com PCM) e OpenELAB (600 mAh, JST 2,0, 5,8–6,0 mm). Todas **NÃO verificadas**. Mensagem a enviar antes de comprar (cópia abaixo).
  > "Hello, before I order the 603040 3.7 V cell (800 mAh): please send the manufacturer's outline drawing or datasheet with the MAXIMUM thickness × width × length **including the protection circuit and its tape**, the PCM maximum charge current, and the connector/wire type and length. I need the pack to fit inside 6.3 × 31 × 41 mm and to charge at 0.5 A; I can accept a 2-pin 1.25 mm (Molex/MX1.25) connector with + on pin 1. Can you also confirm the capacity printed on the cell? Thank you." Cabo com plugue de **2 vias 1,25 mm (tipo MX1.25)** e **+ no pino 1** (o J2 da placa tem pino 1 = VBAT). Informar capacidade e **corrente máxima de carga ≥ 0,5 A** (a placa carrega a ~500 mA). |
| 3 | Microfone **ICS-43434 em flex EV_ICS-43434-FX** (TDK) | 1 (ideal 2) | FIRME | Flex de 25 mm com cauda de 6 contatos (ordem 1 LR, 2 WS, 3 SD, 4 SCK, 5 VDD, 6 GND, AN-000088). |
| 4 | Conector **ZIF 6 vias, 0,5 mm** (Molex 0527450697, citado na AN-000088) | 2 | CONFERIR | Não obtive o datasheet; conferir altura e se é o de contatos para cima ou para baixo da flex. |
| 5 | **MAX98357A** | — | CONFERIR | Duas rotas: (a) **protótipo**: breakout pronto (não cabe no puck: a placa própria prevista é de 7,5 × 14 mm), só para testar o áudio e o firmware; (b) **produto**: o chip em TQFN-16 3 × 3 mm + a **placa própria que ainda não existe** (layout e fabricação de PCB, solda de QFN com ar quente). Código completo do chip: conferir no distribuidor. |
| 6 | Alto-falante **Soberton SP-1511S-2**, 8 Ω, 15 × 11 × 2,85 mm | 1 (ideal 2) | FIRME | O PDF do fabricante não foi obtido; as cotas vêm da listagem do DigiKey. |
| 7 | Botão tátil **Omron B3F-1000** | 2 (ideal 4) | FIRME | — |
| 8 | Resistores/capacitores **0603**: 10 µF, **2 × 100 nF** (um no amp, um no mic), 1 × 100 kΩ, 1 × 2 kΩ, 2 × 33 Ω (opcionais) | 2 de cada (sobra) | FIRME (valores conferidos nos datasheets, exceto os 33 Ω) | **Datasheets (2026-12-15):** MAX98357A: bypass de VDD com 0,1 µF + 10 µF; 2 kΩ em série com SD_MODE quando VDD < VDDIO (bateria < 3,3 V). ICS-43434: 100 kΩ de pull-down na linha SD e 0,1 µF X7R no VDD, junto ao pino. Os **33 Ω em série** (BCLK/DIN) **não estão em datasheet**: prática de projeto, opcionais. Capacitores de 10 µF e 100 nF: cerâmicos, X7R, 10 V ou mais. Obs.: não sei se a flex EV_ICS-43434-FX já traz o 100 nF; se trouxer, o do mic sobra. |
| 9 | Fio fino de silicone 30–32 AWG (vermelho, preto e 3–4 cores), solda, fluxo, fita Kapton | — | FIRME | — |
| 10 | Cabo USB-C (só carga) | 1 | FIRME | — |
| 11 | Parafusos **M2/M2,5** da casca (4) | 4+ | ADIAR | Diâmetro e comprimento não estão fechados em `DIMENSOES.md`. |
| 12 | Filamento e impressora 3D | — | ADIAR | Nada foi impresso nem fatiado ainda; material e tolerâncias a decidir. |

## Não comprar ainda
- **Chave liga/desliga:** decisão provisória é não ter chave.
- **Qualquer coisa que dependa do pino 1 dos headers H1/H2:** é suposição (ponta do USB-C, ímpares na coluna externa). Confirme na placa física antes de soldar.
- **BQ24074:** arquivado (a carga é pelo ETA6096 da placa Waveshare).

## Ordem sugerida
1. Itens 1, 3, 4, 6, 7, 9 e 10 (baixa dúvida).
2. Item 2 depois de pedir as medidas ao vendedor.
3. Item 5(a) para testar o áudio; o 5(b) só depois de ter o layout da placa do amp.
4. Item 8 depois de conferir os valores.
