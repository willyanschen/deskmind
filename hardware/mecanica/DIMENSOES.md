# Registro de dimensões para o modelo 3D

Fonte única de verdade para o modelo 3D do DeskMind. **Nenhum sólido entra no
modelo sem uma linha aqui.** O objetivo é impedir que o Claude/Blender invente
medidas ou escale a partir do JPEG.

- **Unidade:** milímetro (mm).
- **Sistema:** origem no centro da base do puck, Z para cima, +Y para a frente
  (lado da tela), +X para a direita de quem olha a tela.
- **Tolerância de projeto:** 0,2–0,4 mm para peças impressas; 0,5 mm de folga
  mínimo para componentes; 0,5 mm de inchaço para bateria.
- **Versão:** 2026-12-14 (linhas da XIAO abaixo são históricas: a placa do produto passou à Waveshare, ver as linhas novas; adicionadas antena FPC, U.FL, USB-C e pads BAT± da XIAO;
  ver `docs/auditoria-hardware.md`). Anterior: 2026-12-11 (inicial).

## Hierarquia da fonte

1. **Datasheet oficial do componente exato** — dimensões do envelope, package,
   desenho mecânico e tolerâncias.
2. **Desenho 2D/3D do fabricante do módulo/breakout** — quando o datasheet é do
   CI/controlador e não da placa vendida.
3. **Medição com paquímetro** — da peça real; registrar data e instrumento.
4. **Estimativa** — só para layout inicial; marcar `estimado`, usar folga ≥ 1 mm
   e nunca aceitar como encaixe final.

> **Regra crítica:** datasheet de controlador (GC9A01, ST7789V) não define a
> placa do display; datasheet de CI (MAX98357A, BQ24074, TP4056) não define o
> breakout. Nesses casos, a dimensão vem do desenho do fabricante do módulo ou
> de medição. O JPEG de referência serve para forma/estilo, **nunca** para
> escala.

## Registro

| Componente / variante | Envelope (mm) | Fonte | Tipo | Status | Observações |
|---|---|---|---|---|---|
| **Waveshare ESP32-S3-LCD-1.28** (placa integrada; D2) | Círculo R 18,25 (Ø36,5); largura da base do USB-C 18,37 e conector 12,81; USB-C sai 5,48 além da corda (≈ 3,0 além do círculo); furos dos headers a 27,00. **Espessura: TBD** (não encontrada) | Wiki Waveshare, desenho "Dimensions" (imagem lida) e esquema oficial | Oficial (desenho) | Provisório | Substitui XIAO + módulo de tela. Tela Ø32,4 na face oposta aos componentes. BOOT/RESET na face dos componentes. Antena cerâmica: posição `TBD` (suposta na borda oposta ao USB-C) |
| *(substituída em 2026-12-14)* XIAO ESP32S3 (base, sem headers) | 21,0 × 17,8 × 5,0 | Datasheet XIAO ESP32S3, §2 / Tabela 2-1, p. 21 | Oficial | Confirmado | Com headers pré-soldados a altura aumenta; medir a peça real |
| XIAO ESP32S3 — antena FPC (A-02) | 37,40 × 17,50 (±0,20); cabo 80,00; raio de dobra ≥ 5,00 | Datasheet XIAO ESP32S3, §7.5.3 / Tab. 7-7, p. 78–79 | Oficial | Confirmado | Fora do envelope da XIAO. Longe de bateria, tela e metal; sem pressão (§8.2.2, p. 86). Posição no puck: TBD; validar por teste de RF |
| XIAO ESP32S3 — U.FL (ANT1) | Origem em X 4,039; Y 19,406 (±0,10), vista superior com a borda USB em cima | Datasheet XIAO, Tab. 7-7, p. 79 | Oficial | Confirmado | Reservar folga para o conector e o cabo |
| XIAO ESP32S3 — USB-C | Protrusão 1,80 (±0,10); corpo 8,98 × 7,30; abertura recomendada 11,00 × 8,00; plugue 15,00 livres | Datasheet XIAO, §7.5.1 / Tab. 7-5, p. 77 | Oficial | Confirmado | Keep-out do recorte; checar conflito com o dock |
| XIAO ESP32S3 — pads BAT± | Cobre 2,032 × 1,016; BAT+ centro (13,335; 10,160), BAT− (13,335; 8,255) | Datasheet XIAO, Tab. 7-9, p. 80 | Oficial | Confirmado | Face inferior, sem conector e sem proteção de polaridade (p. 42) |
| ESP32-S3-DevKitC-1 | 62,74 × 25,40; espessura/headers a confirmar | Desenho de dimensões citado no guia Espressif (PDF/DXF), p. 395 | Oficial (desenho) | Pendente anexar | Valor de 62,74 × 25,40 vem do docs/01; baixar o desenho oficial |
| Módulo Waveshare 1,28" (240×240, sem toque) | Placa 40,4 × 37,5 com contorno Ø37,5; área ativa Ø32,4. **Espessura total ≈ 5,1** (STEP: níveis Z de −1,15 a 3,95 acima do vidro; ver nota) | Waveshare wiki (3D Drawing .zip, `0508.stp`, medido nos pontos do STEP) e página do produto | Oficial do módulo (derivado do STEP) | Provisório | A espessura 5,1 é a extensão Z da geometria do STEP com a placa em Z≈0,45 e o ponto mais alto da pilha em 3,95 (≈11 mm de extensão total inclui o conector/pinos, Z −5,0 a 6,05); **não é cota rotulada**: conferir em CAD. Se o módulo comprado for outro, repetir |
| **Waveshare ESP32-S3-LCD-1.28 V1.1 — desenho 2D oficial** | PCB Ø36,5; comprimento com a aba do USB-C 39,5 (STEP: y −21,12 a +18,39); LCM 35,60 ±0,10; POL 34,74 ±0,20; área ativa Ø32,40; vidro do LCD 1,55 ±0,10; headers 2×10 de 13,10 de comprimento, passo 1,27; USB-C a 14,75 da borda inferior | `hardware/datasheets/placas/waveshare_wiki_20261215/desenho2d_oficial.pdf` (wiki Waveshare, e-mail de 2026-12-15) | Oficial | Confirmado |
| **Waveshare ESP32-S3-LCD-1.28 — espessura (STEP oficial `ESP32-S3-LCD-1_28.stp`)** | Frente do vidro z=0; módulo LCD até z −1,7; PCB 1,6 mm (z −1,8 a −3,4); **até o topo dos headers 2×10 (3,0 × 13,1, corpo de 4,5): 7,9 mm**; sem os headers, a peça mais alta (conector da placa, x −10,8 a −3,2) chega a 6,7 mm; USB-C z −2,7 a −6,3 | Medido na geometria do STEP (207 sólidos); 7,9 − 3,4 = 4,5 mm de header | Oficial (medido no modelo do fabricante) | Substitui o proxy 7,5 mm; **excede o limite de 7,5 do puck em 0,4 mm** |
| Módulo ST7789V 1,69" | 31,5 × 39,0; área ativa 27,972 × 32,634 | Desenho Waveshare (a anexar) | Oficial do módulo | Pendente anexar | Espessura do módulo e posição do FPC: TBD; medir |
| INMP441 (componente) | 4,72 × 3,76 × 1,00 | Datasheet INMP441, p. 1 e outline p. 19 | Oficial | Confirmado | Breakout vendido (~14 × 14 mm) é outra peça: medir |
| ICS-43434 (componente) | 3,50 × 2,65 × 0,98 | Datasheet ICS-43434, p. 1 e outline p. 19 | Oficial | Confirmado | Breakout/flex: medir; furo de som ≥ 0,5 mm |
| MAX98357A (CI) | 3,00 × 3,00 × 0,75 (TQFN); 1,345 × 1,435 × 0,64 (WLP) | Datasheet MAX98357A, p. 1 e package | Oficial | Confirmado | Breakout: ver linha seguinte |
| MAX98357A breakout Adafruit #3006 | 19,4 × 17,8 × 3,0 | Página do produto Adafruit (Micro Center cita 20,32 × 17,78 × 2,54) | Fabricante/varejo | Provisório | Duas fontes divergem em ~1 mm; usado 19,4 × 17,8 × 3,0 (pior caso). Se comprar outro breakout, repetir |
| ICS-43434 flex EV_ICS-43434-FX (TDK) | Comprimento 25,00 (x −2,29..22,71, origem na porta do mic); cabeça 4,40 de largura até x=6,20; pescoço 3,50 ±0,07; R0,40 (2) e chanfros 45° × 0,30 (2) na ponta; stiffener 6,0 na cauda; espessura na borda dos pinos 0,30; ZIF 6 vias, passo 0,5 | TDK/InvenSense AN-000088 rev 1.0, Fig. 3 (corrigido em 2026-12-15: a linha anterior dizia cabeça ~6,2 × 3,5) | Oficial | Confirmado | Filme 0,10, stiffener 0,20: estimados |
| ICS-43434 breakout Adafruit | 16,51 × 12,70 (contorno da camada Dimension no `.brd`) | Repositório Adafruit-I2S-MEMS-Microphone-Breakout-PCB (EagleCAD) | Fabricante (arquivo de projeto) | Provisório | Espessura com componentes: TBD (PCB padrão 1,6 + chip 0,98). Posto em pé na parede: 16,5 × 2,6 |
| Alto-falante Soberton SP-1511S-2 | 15,0 × 11,0 × 2,85; 8 Ω; 700 mW; 200 Hz–3,4 kHz; ~83 dB a 100 mW; fo 850 Hz; porta no topo | DigiKey (listagem do fabricante); PDF do fabricante não obtido | Varejo/fabricante | Provisório | Escolhido para o puck (projeto). Conferir o PDF antes de comprar; o fo e o SPL vêm só da listagem |
| Botão tátil Omron B3F-1000 | 6 × 6; altura 4,3 (plunger plano); força 0,98 N ±0,29; pré-curso 0,25 | Datasheet Omron B3F (cópia arquivada Purdue) e distribuidores | Oficial (cópia) | Provisório | Uma listagem diverge (1,27 N). Usar como referência de forma; confirmar na peça comprada |
| BQ24074 (CI) | 3,00 × 3,00 (VQFN-16) | Datasheet BQ24074, Device Information / package | Oficial | Confirmado | Módulo/breakout: medir; altura do módulo TBD |
| TP4056 (CI) | SOP-8 (dimensões do package no datasheet) | Datasheet TP4056 | Oficial | Confirmado | Breakout (~25 × 19 mm) é outra peça: medir; usado só na bancada |
| NCR18650B | Ø máx. 18,5 × 65,3 | Datasheet NCR18650B, p. 1 | Oficial | Confirmado | Não cabe no puck; alternativa de dock/corpo maior |
| LiPo 603040 | 6 × 30 × 40 (nominal; varejo lista 5,8–6,0); diagonal 50,0 | Sem datasheet oficial; só anúncios de varejo | Secundária (varejo) | Provisório | Conectores variam (JST-PH 2,0 ou SH 1,0 de 3 fios, conferir polaridade) | Bateria do puck; prever inchaço 0,5 mm e folga 0,5 mm |
| LiPo **PKCell LP503035** 500 mAh (1S PCM S-8261DAA-M6T1U) | **MÁX 5,3 × 30,5 × 38,0 incluindo o PCM** (desenho §14, p. 9); diagonal 48,7 (calculada); fios UL1007 24 AWG, 20 ± 3 mm, pontas descascadas 3 mm (sem conector) | Especificação do fabricante PKCell, datasheet de 2020-10-10 (`LP503035.pdf`, hospedado pela DigiKey), §3, §14 e p. 3 | Oficial (fabricante) | Confirmado no documento; célula física não medida | Plano B da bateria (DECISOES.md). Cabe no envelope 6,3 × 31 × 41 e no Ø interno ~56 mm (folga ~7 mm na diagonal). Precisa de conector MX1.25 soldado/crimpado (VBAT no pino 1). Carga máx. **250 mA (0,5 C)**, descarga cont. 500 mA, 450 mAh mín. / 500 típ. |
| LiPo 603040 com PCM em fita (foto do vendedor ZECA 603040 600 mAh) | ~51,9 × 30,6 (corpo prateado ~40 + PCM/fita ~11,9); espessura nominal 6,0; conector 2 vias ~5 × 3,5 × 3 | Foto OpenELAB (`fotos_referencia/lipo_603040_openelab.jpg`), escala assumindo corpo = 40 mm | Estimada (foto) | Provisório | RISCO: diagonal ~60 mm > Ø interno ~56 mm do puck; célula de 600 mAh, não 800; medir a célula real |
| LiPo 603450 | 6 × 34 × 50 (nominal); diagonal 60,47 | Sem datasheet oficial; medir a célula | Medido (pendente) | Provisório | **Não cabe** em Ø interno ~56 mm; precisaria de Ø 67–68 mm |
| LiPo 103450 | 10 × 34 × 50 (nominal); diagonal 60,47 | Sem datasheet oficial; medir a célula | Medido (pendente) | Provisório | Também exige puck de 67–68 mm; descartada para o modelo |
| Alto-falante 8 Ω 3 W (bancada) | Ø 20–36 × 3–8 (típico) | Sem datasheet | Estimado | Só bancada | O produto usa o SP-1511S-2 (linha acima) |
| Conector USB-C | Desenho do fabricante | Desenho do componente | Oficial | Pendente | Usar o desenho de recorte e a altura de acoplamento |
| Pogo pins | Desenho do fabricante | Desenho do componente | Oficial | Pendente | Definir curso, diâmetro e força antes do dock |
| PCB principal | Espessura 1,6 (padrão); contorno do projeto | Projeto | Projeto | Pendente | Fechar contorno no esquema/3D |
| Botões táteis 6 × 6 | ver Omron B3F-1000 acima | — | — | — | — |
| Puck (projeto) | Ø 60 × 22; parede 2,0; tampas 1,5; interno Ø 56 × 19 | `hardware/mecanica/PROJETO-CARCACA.md`, `layout-v01/layout_v01.py` | Projeto | Aprovado 2026-12-14 | Substitui Ø58×20. Eixos: X à direita, Y para cima, Z da tampa traseira para a tela |

> **Componentes detalhados (v0.5):** a geometria fina de cada peça (e tudo o que é estimado) está em
> [`COMPONENTES-3D.md`](COMPONENTES-3D.md); as linhas acima continuam sendo a fonte das cotas oficiais.

## Regras de modelagem

1. **Vinculação:** cada objeto do `.blend` deve ter a linha correspondente neste
   registro (nome do objeto = nome do componente + variante).
2. **Sem escala por imagem:** o JPEG de referência não define nenhuma cota.
3. **Envelope vs. detalhe:** modelar primeiro o envelope máximo (incluindo
   conectores e cabos); depois o detalhe visual. O envelope é o que decide o
   encaixe.
4. **Keep-out:** reservar volumes para:
   - curso do USB-C e do plugue;
   - pinos/pads de solda e conectores;
   - raio de dobra dos fios (≥ 3× o diâmetro do cabo);
   - área de antena da XIAO/DevKitC (sem metal em cima);
   - dissipação do BQ24074/TP4056 longe da bateria;
   - furo de som do microfone e volume traseiro do alto-falante.
5. **Parede e impressão:** parede 2,5 mm; tolerância 0,2–0,4 mm; prever
   orientação de impressão, suportes e alívio de tensão.
6. **Bateria:** usar a fórmula `√(a² + b²) + 2·folga ≤ D` para cavidade
   circular; nunca comprimir a célula; prever inchaço.
7. **Validação:** gerar um relatório de encaixe com *bounding boxes*, folgas e
   interseções; comparar com este registro antes de aprovar.
8. **Versionamento:** mudou a peça, muda a linha e a versão do modelo; não
   sobrescrever medidas antigas sem registrar o motivo.

## v0.6 (opção B) — cotas de PROJETO (escolhidas, não medidas nem de datasheet)

Arquivos: `modelo3d/cad_v06.py`, `cad_dock_v06.py`, `componentes_v06.py`, `montagem_v06.py`. A v0.5 fica como estava.

| Item | Valor | Fonte |
|---|---|---|
| Altura do puck H | 16,2 mm (v0.6c: vidro da tela rente à face, rebaixo 0,1; tampa 1,5 + bateria 6,5 + placa 7,5 proxy + 2 folgas de 0,3; placa frontal de 1,2 só fora da tela, com colar de retenção do PCB) | projeto (v0.6b); a placa de 7,5 continua proxy (espessura real TBD); folgas de 0,3 exigem medir a placa real |
| Janela da tela e bisel | janela Ø35,4 (mostra o vidro do módulo, Ø35 estimado); bisel preto Ø35,4–Ø44 x 0,6 embutido na face, peça separada (`puck_bisel.stl`) | projeto |
| Amplificador | placa própria 7,5 x 14,0 x 1,0 na camada da bateria (x 16–23,5; y −12–2); CI QFN 3x3x0,75 | placa: projeto (a desenhar no KiCad); CI: datasheet |
| Passivos da placa do amp | 3 caixas 1,6 x 0,8 x 0,5 | estimado |
| Filetes do puck | frente 2,0 mm; traseira da tampa 1,2 mm | projeto |
| Base do dock | 66 x 64 x 6,0; cantos 20 (atrás) e 9 (frente); bordas 1,6 (topo) e 0,8 (fundo) | projeto |
| Canal da escora | 25 x 4,6 de profundidade; rebaixo de trava 0,8 | projeto |
| Escora | quadro vazado 24 x 3,2; L = 31,66 mm; trilhos de 4,5 | projeto (calculada pelo script) |
| Orelhas da dobradiça | barril de raio 4,6, eixo a 9,6 mm da mesa | projeto |
| Conjunto fechado | 22,2 mm de altura | resultado do CAD |

Verificado: interferência zero nas poses aberta e fechada (CadQuery). Não verificado: impressão, encaixe real, malha fechada dos STL novos.

### v0.7 (aproximação 1:1 da prancha do dock) — cotas de PROJETO

| Item | Valor | Fonte |
|---|---|---|
| Berço em arco | placa de 3,0 com topo redondo (r 33) e lados retos, aro de retenção r 30,35–33 x 2,5; o puck assenta no berço (removível) | projeto |
| Barril da dobradiça | R 3,0, comprimento 41 (|x| ≤ 20,5), eixo 1,5 acima da face inferior do berço | projeto |
| Bisel preto | Ø35,4–Ø48 x 0,6 (vidro preto da prancha; a tela real continua Ø32,4) | projeto |
| Canal da escora / escora | 38 de largura; escora em quadro 36 x 3,2 (L = 32,13) | projeto |
| Conjunto fechado | 25,2 mm (puck de 16,2 + berço 3,0 + base 6,0) | resultado do CAD |

Verificado: interferência zero nas poses aberta e fechada. Não verificado: impressão, retenção do puck no berço, malha fechada dos STL.

## Critérios de aceitação do modelo 3D

- [ ] Todos os sólidos têm linha neste registro e fonte declarada.
- [ ] Nenhuma cota veio de escala do JPEG.
- [ ] *Bounding boxes* dentro da tolerância do registro.
- [ ] Bateria 603040 entra e sai sem compressão; folga ≥ 0,5 mm.
- [ ] Tela GC9A01 centralizada; área ativa visível; moldura mínima.
- [ ] USB-C/pogo alinhados e acessíveis com o cabo/plugue.
- [ ] Parafusos M2/M2,5 e bossas com pelo menos 2 pontos de fixação da PCB.
- [ ] Microfone com furo de som e vedação; alto-falante com volume acústico.
- [ ] Carregador separado termicamente da bateria.
- [ ] Modelo exportado em `.blend` + `.step`/`.stl` e conferido em escala 1:1.
