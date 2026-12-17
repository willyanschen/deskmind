# Datasheets do DeskMind

Acervo de fichas técnicas organizado por **grupo de componente**. Cada pasta
reúne um tipo de peça e o nome do arquivo é a própria peça, em minúsculas. A
tabela distingue **bancada**, **produto** e alternativas ainda documentadas.
Datasheets de alternativas descartadas foram movidos para
`archive/2026-12-12-limpeza/datasheets/`.

## Estrutura

```text
hardware/datasheets/
├── placas/          MCUs e módulos
├── telas/           displays
├── microfones/      captura de áudio
├── amplificadores/  saída de áudio
├── carregadores/    carga e power-path
├── baterias/        células e packs
└── LEIA-ME.md       este índice
```

Alternativas descartadas ficam em `archive/2026-12-12-limpeza/datasheets/` e não
fazem parte da BOM atual.

## Placas (MCU)

| Uso | Arquivo | Peça | Papel |
|---|---|---|---|
| Bancada | [devkitc-1-guia.pdf](placas/devkitc-1-guia.pdf) | ESP32-S3-DevKitC-1 | Guia oficial da placa; cobre também a DevKitM-1 (seção 6.1) |
| Bancada | [esp32-s3-wroom-1.pdf](placas/esp32-s3-wroom-1.pdf) | ESP32-S3-WROOM-1 | Datasheet do módulo usado na DevKitC-1 |
| Produto (substituída em 2026-12-14) | [xiao-esp32s3.pdf](placas/xiao-esp32s3.pdf) | Seeed XIAO ESP32S3 | Alternativa v0.3; a placa do produto agora é a Waveshare ESP32-S3-LCD-1.28 (wiki e esquema oficiais; PDF do esquema ainda não arquivada aqui) |
| Produto | [waveshare-esp32-s3-lcd-1.28-esquema-v1.1.pdf](placas/waveshare-esp32-s3-lcd-1.28-esquema-v1.1.pdf) | Waveshare ESP32-S3-LCD-1.28 (esquema V1.1) | Do repositório oficial `waveshareteam/ESP32-S3-LCD-1.28`; R3 = 360 kΩ (500 mA), divisor 200k/100k; sem desenho 3D no repositório |

## Telas

| Uso | Arquivo | Peça | Papel |
|---|---|---|---|
| Bancada | [st7789v.pdf](telas/st7789v.pdf) | ST7789V | Controlador da tela principal 1,69" (240×280) |
| Produto | [gc9a01.pdf](telas/gc9a01.pdf) | GC9A01 | Tela redonda 1,28" (240×240) do puck |

ST7735 e SSD1306 foram descartadas e estão no arquivo de limpeza.

## Microfones

| Uso | Arquivo | Peça | Papel |
|---|---|---|---|
| Bancada | [inmp441.pdf](microfones/inmp441.pdf) | INMP441 | Microfone I2S da bancada |
| Produto | [ics-43434.pdf](microfones/ics-43434.pdf) | ICS-43434 | Microfone I2S menor, para o puck |

MAX9814 e SPH0641LU4H-1 foram descartados e estão no arquivo de limpeza.

## Amplificadores

| Uso | Arquivo | Peça | Papel |
|---|---|---|---|
| Bancada e produto | [max98357a.pdf](amplificadores/max98357a.pdf) | MAX98357A | Amp + DAC I2S principal |

PCM5102A, PAM8403 e PAM8302A foram descartados e estão no arquivo de limpeza.

## Carregadores

| Uso | Arquivo | Peça | Papel |
|---|---|---|---|
| Bancada | [tp4056.pdf](carregadores/tp4056.pdf) | TP4056 | Carregador LiPo da bancada (sem power-path) |
| Produto | [eta6096.pdf](carregadores/eta6096.pdf) | ETA6096D3K (ETA Solution, 8 pág.) | Carregador da placa Waveshare; baixado pelo usuário em 2026-12-15 (o LCSC bloqueia download automático) |
| Produto (substituída) | [xiao-esp32s3.pdf](placas/xiao-esp32s3.pdf) | XIAO ESP32S3 | Alternativa v0.3; carga e power-path integrados (~100 mA) |

O BQ24074, o IP5306 e o MCP73831 foram arquivados. O BQ24074 continua
documentado como alternativa futura com boost 5 V, mas não está na BOM do MVP.

## Baterias

| Uso | Arquivo | Peça | Papel |
|---|---|---|---|
| Alternativa | [ncr18650b.pdf](baterias/ncr18650b.pdf) | Panasonic NCR18650B | 18650 para corpo maior/dock (3.350 mAh típ., 48,5 g; 18,5×65,3 mm) |

Bancada: LiPo 603450, 3,7 V, 1200 mAh. Produto: LiPo 603040, ~800 mAh. Nenhuma
das duas tem datasheet público de fabricante; ver a seção abaixo.

## Sem datasheet público

Estes itens entram na BOM, mas não têm PDF de fabricante específico. Usar as
especificações da loja e o bom senso de bancada.

- **Bateria de bancada:** LiPo 603450, 3,7 V, 1200 mAh, 6×34×50 mm.
- **Bateria do produto:** LiPo 603040, 3,7 V, ~800 mAh, 6×30×40 mm.
- **Alto-falante — Opção 1:** 8 Ω, 3 W, mini.
- **Base de carga:** USB-C macho, pogo pins ou Qi (fase futura).
- **Passivos:** resistores, capacitores, jumpers, botões táteis 6×6 mm.
- **Protoboard/PCB e cabo/fonte USB-C 5 V 2 A.**

## Convenção de nomes

- Pastas no plural e em minúsculas: `placas/`, `telas/`, `microfones/`,
  `amplificadores/`, `carregadores/`, `baterias/`.
- Arquivo = peça em minúsculas, com hífens: `gc9a01.pdf`, `bq24074.pdf`,
  `xiao-esp32s3.pdf`.
- A opção (1, 2, 3…) fica na tabela, não no nome do arquivo.
- Peça nova: criar o PDF na pasta do grupo e adicionar uma linha na tabela.
- Se o grupo ainda não existir, criar uma pasta no mesmo nível e atualizar a
  estrutura acima.

## Observações

- Vários PDFs são de versões próximas do componente; conferir a revisão antes
  de usar uma medida crítica.
- O guia da DevKitC-1 é o documento mestre do ESP-IDF e inclui a DevKitM-1.
- Arquivos validados como PDF de verdade (cabeçalho `%PDF`) na data do download.
- O puck usa a **Waveshare ESP32-S3-LCD-1.28** (MCU + GC9A01 + carregador ETA6096), **ICS-43434**, **MAX98357A** e
  **603040**; a carga é do ETA6096 da placa (padrão 1 A, a reduzir). A geometria e as pendências estão em
  `docs/01 - Handoff 3D e Baterias.md` e `hardware/DECISOES.md`.
