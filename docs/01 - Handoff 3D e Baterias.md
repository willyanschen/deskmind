---
title: "DeskMind — Handoff 3D e Baterias"
aliases:
  - Handoff DeskMind
  - DeskMind 3D e Baterias
tags:
  - deskmind
  - hardware
  - bateria
  - modelagem-3d
  - handoff
  - claude
projeto: DeskMind
status: em-andamento
atualizado: 2026-12-12
fontes:
  - auditoria local dos arquivos do projeto
  - pranchas de referência em hardware/modelo/
  - datasheets em hardware/datasheets/
---

# DeskMind — Handoff 3D e Baterias

> [!info] Para o Claude
> Esta nota é o contexto limpo para continuar o desenvolvimento. O projeto tem
> configuração local em `.obsidian/`; o cofre `HACKIES 2026` é de outro projeto e
> não deve ser usado. As notas ficam em `docs/`, dentro do projeto.

**Mapa da nota:** [[#Status Atual e Resumo do Projeto]] ·
[[#Análise das Baterias (Mistério da Opção 1 vs. Especificações da Opção 2)]] ·
[[#Dimensões e Restrições do Modelo 3D / Boneco]] ·
[[#Matriz de Compatibilidade e Adaptações de Hardware]] ·
[[#Próximos Passos e Pendências Técnicas]]

Notas e arquivos relacionados: [[RELATORIO-PESQUISA]] · [[DECISOES]] ·
[[DIMENSOES]] · [[ESQUEMA]] · [[LEIA-ME]] ·
[[03 - Auditoria e Skills]] ·
[LaTeX do projeto](../latex/deskmind-pesquisa-planejamento.tex) ·
[Modelo DeskMind](../hardware/modelo/dock/modelo-dock.jpeg) ·
[Robô Pixelado](../hardware/modelo/avatar/robo-pixelado.jpeg)

> **Atualização 2026-12-14:** o produto agora usa a **Waveshare ESP32-S3-LCD-1.28** (tela e carregador ETA6096 na placa) no lugar da XIAO + módulo GC9A01. As menções à XIAO neste texto são **históricas**; vale `hardware/DECISOES.md` (D1, D2, D4).

> [!important] Bancada × produto
> **Bancada:** DevKitC-1, ST7789 1,69", INMP441, TP4056 e 603450 externa.
> **Produto:** XIAO ESP32S3, GC9A01 1,28", ICS-43434, MAX98357A, 603040 e
> carregador integrado da XIAO (D4). O puck é Ø 60 × 22 mm (aprovado em 2026-12-14; ver `hardware/mecanica/PROJETO-CARCACA.md`). A 603450 **não**
> entra no produto.

---

## Status Atual e Resumo do Projeto

**DeskMind** é um pet digital de mesa com ESP32-S3 que serve de interface de voz
para o PC: captura áudio, mostra expressões e conversa com uma **ponte Python**
no computador. O ESP32 é “burro de propósito”; a ponte faz ASR, LLM, validação e
execução. Uso pessoal e aprendizagem, sem fins comerciais.

**Equipe (5 pessoas):**

- Douglas Milani
- Iago Felix
- Nickolas Rodolphi (colaborador)
- Thiago Andrade (colaborador)
- Willyans Chen

**Artefatos no workspace:**

| Caminho | O que é | Estado |
|---|---|---|
| `RELATORIO-PESQUISA.md` | Relatório em Markdown | Em revisão (bancada × produto) |
| `latex/deskmind-pesquisa-planejamento.tex` | Documento principal | 31 páginas; compilado em 12/12 |
| `latex/secoes/01..07-*.tex` | Seções | Revisadas e compiladas em 12/12 |
| `hardware/datasheets/` | 10 PDFs ativos por grupo + `LEIA-ME.md`; 10 alternativas no arquivo | Auditado |
| `hardware/modelo/dock/modelo-dock.jpeg` | Prancha do dock dobrável (6 vistas) | Referência |
| `hardware/modelo/avatar/robo-pixelado.jpeg` | Prancha de expressões do personagem | Referência |
| `hardware/modelo/` | **Nenhuma malha 3D** (`.blend`, `.glb`, `.stl`, `.step`) | Ausente |
| `.claude/skills/` | 12 Skills locais (podadas em 16/12) (não são código do produto) | Fonte compartilhada; ver [[03 - Auditoria e Skills]] |

**O que já está no LaTeX (verificado):**

- **Peças opcionais:** linhas 12–14 da BOM (IMU MPU6050, RTC DS3231, microSD) e
  a seção “Alternativas de componentes e critérios de escolha”; a base de recarga
  é opcional em `06-produto.tex`.
- **Ideias de compatibilidade:** tabela de alternativas (placa, tela, microfone,
  amplificador, carregador, bateria, base), “Como decidir”/“Recomendação”,
  seção de mobilidade/base, API compatível com OpenAI (Ollama/LM Studio) e notas
  de portabilidade macOS/Linux.
- **Programa para conectar PC e DeskMind:** `05-software.tex`, seção
  “Programa-ponte DeskMind (especificação)” (`sec:ponte`): módulos, protocolo
  JSON, fluxo, config TOML, segurança, roadmap M0–M6 e estrutura de pastas;
  “Funcionalidades estendidas da ponte” (`sec:extensoes`) cobre e-mail, busca,
  fontes acadêmicas, IA local e documentação.
- **Lacuna:** o modelo 3D/dock ainda **não** aparece no LaTeX. A tela redonda
  já foi conciliada: GC9A01 no produto e ST7789 na bancada (D1).

**Correções feitas nesta retomada:**

- Nickolas Rodolphi e Thiago Andrade adicionados à equipe (capa,
  `01-fundamentos.tex`, `README` e `RELATORIO-PESQUISA.md`).
- Removidas as funções individuais das listas de equipe (LaTeX, `README` e
  relatório) e a página vazia “Lista de Tabelas” do LaTeX.
- Removida uma seção duplicada “Segurança e privacidade” (aparecia como 16 e 17).
- Corrigidos overfull: lista de modelos do Whisper, `TFT_eSPI`/`LovyanGFX`,
  namespace do DPAPI, lista WinForms/WPF, recuo das `tabularx` e larguras da BOM
  e da tabela de alternativas.
- Compilação em 12/12: **31 páginas, 0 erros, 0 overfull** (underfull
  benignos; aviso de `babel` sobre `brazil` obsoleto).

---

## Análise das Baterias (Mistério da Opção 1 vs. Especificações da Opção 2)

### Resultado da auditoria

A **Opção 1 não foi descartada nem perdida**: ela continua sendo a bateria da
**bancada**, documentada no LaTeX e no relatório. No **produto**, a decisão D3
mudou para a 603040.

- **Opção 1 — LiPo 603450 (bancada):** 3,7 V, 1200 mAh, **6 × 34 × 50 mm**,
  cerca de R$ 60; link de loja no `04-hardware.tex` e no
  `RELATORIO-PESQUISA.md`.
- **Por que não há PDF:** é uma célula *pouch* genérica, sem datasheet oficial de
  fabricante. O índice `hardware/datasheets/LEIA-ME.md` já registra isso em
  **“Sem datasheet público”**. Não há arquivo oculto, temporário, `.part` ou
  cópia em `Downloads`/`Temp`.
- **Opção 2 — 18650 NCR18650B:** é a **primeira alternativa** da tabela de
  hardware, por isso recebeu o rótulo “Opção 2”. O datasheet existe e está em
  `hardware/datasheets/baterias/ncr18650b.pdf`.

> [!note] Conclusão
> A numeração segue a tabela de alternativas: **Opção 1 = 603450 (bancada)**;
> **Opção 2 = alternativa 18650**. A 603450 não precisa ser “redefinida” por
> falta de datasheet; se o documento exigir fonte primária, pedir a ficha ao
> vendedor ou trocar por uma LiPo de marca com datasheet.

> [!warning] Atualização de decisão (2026-12-11, revisada em 2026-12-12)
> A 603450 **não cabe** no puck (Ø 60 mm, interno ~56 mm): a diagonal da face
> é 60,5 mm. A decisão de produto passou a ser a **603040** no puck; ver
> `hardware/DECISOES.md` (D3).

### Comparação técnica

| Item | Opção 1 — LiPo 603450 (bancada) | Opção 2 — 18650 NCR18650B |
|---|---|---|
| Química | LiPo (pouch) | Li-ion (cilíndrica) |
| Tensão nominal | 3,7 V | 3,6 V |
| Capacidade | 1200 mAh (nominal) | 3350 mAh típ. / 3250 mAh mín. |
| Dimensões | 6 × 34 × 50 mm | 18,5 × 65,3 mm |
| Peso | ~25–30 g (estimar) | 48,5 g máx. |
| Datasheet | Sem PDF oficial | PDF disponível |
| Encaixe no puck redondo | **Não cabe** em Ø interno 50–53 mm (diagonal 60,5 mm) | **Não cabe** (65,3 mm) |
| Encaixe no dock fino | Não é o local previsto | **Não cabe** na base de ~9 mm |
| Autonomia estimada* | 3–6 h | 9–17 h |

\* Nominal = capacidade ÷ corrente média (150–200 mA), com 30–40% de desconto
para perdas, picos e envelhecimento. Números do LaTeX: 3–4 h conservador e ~6 h
otimista para 1200 mAh.

### Leitura para o projeto

- Para o **puck redondo** do modelo, a **603450 não cabe**: a face de 34 × 50 mm
  tem diagonal de 60,5 mm e exigiria Ø interno ≥ 61–62 mm (Ø externo 66–68 mm),
  acima dos 52–58 mm da prancha. No puck de Ø 60 mm, usar a **603040**
  (30 × 40 mm, diagonal 50 mm, ~800 mAh); a folga no canto é de ~1,5 mm.
- A **18650 não cabe no puck** (65,3 mm) nem na base fina do dock (~9 mm). Ela só
  faz sentido em um corpo maior, em um dock com compartimento de bateria mais
  grosso (≥ 20 mm) ou em uma versão “de mesa” sem puck compacto.
- Se a autonomia de 2,5–4 h não bastar, a troca natural é a **603450 no dock**
  (base de 10–12 mm) ou aumentar o puck para 67–68 mm; a **103450**
  (~2000 mAh, 10 × 34 × 50 mm) tem a mesma diagonal de 60,5 mm e também exige
  67–68 mm. No puck de Ø 60 mm, a 603040 é a única célula viável.
- **Consumo de referência:** ocioso 80–120 mA; escutando 120–200 mA; pico do
  amplificador até ~650 mA. O pico não dimensiona a bateria, mas exige
  desacoplamento e proteção.

---

## Dimensões e Restrições do Modelo 3D / Boneco

### O que existe na pasta

Só há **duas pranchas 2D em JPEG**, nenhuma malha 3D:

| Arquivo | Conteúdo | Uso |
|---|---|---|
| `hardware/modelo/dock/modelo-dock.jpeg` (1344 × 756 px) | “White Folding Dock Stand”: 6 vistas (3/4, frontal, traseira, lateral aberta, lateral fechada, perspectiva plano) | Referência do dock/carcaça |
| `hardware/modelo/avatar/robo-pixelado.jpeg` (1152 × 864 px) | 12 expressões do robô (neutro, feliz, ouvindo, pensando, surpreso, bateria fraca, dormindo, confuso, determinado, amor, processando, acenando) | Referência do avatar na tela |

**Importante:** o “boneco” da prancha de expressões é o **personagem exibido na
tela**, não uma malha física. O corpo físico do modelo é o **puck redondo** com
tela, preso a um **dock dobrável**. Os botões visíveis no dock e na lateral
foram ignorados, conforme pedido; serão tratados depois.

### Dimensões estimadas

Como não há escala nem malha, os valores abaixo são **estimativas a partir das
proporções da prancha**, com incerteza de ±15–20%. Servem para decisão de
encaixe, não para fabricar.

| Parte | Dimensão estimada | Observação |
|---|---|---|
| Corpo (puck) — diâmetro externo | **52–58 mm** na prancha; **D6 fixa 60 mm** | Estimativa histórica; decisão atual |
| Corpo (puck) — espessura | **14–20 mm** na prancha; **D6 fixa 22 mm** | Estimativa histórica; decisão atual |
| Diâmetro interno útil | **47–53 mm** na prancha; **D6 adota ~56 mm** | Descontando parede ~2,5 mm |
| Profundidade interna útil | **10–16 mm** na prancha; **D6 adota ~19 mm** | Descontando tampas ~2 mm |
| Volume interno útil | **18–30 cm³** (nominal 24) | Sem bossas/ribs |
| Abertura da tela | **~34–36 mm** | Compatível com display redondo 1,28" |
| Base do dock | **60–70 mm** de lado × **8–12 mm** | Base fina |
| Altura aberta | **70–80 mm** | Inclinação ~65–70° |
| Pilha fechada | **32–40 mm** | Corpo + braço + base |

### Restrições de projeto que o modelo impõe

1. **Frente redonda:** a abertura circular favorece um display redondo
   (GC9A01 1,28") e não o módulo retangular ST7789V2 de 31,5 × 39,0 mm.
2. **Corpo baixo:** 14–20 mm para tela + PCB + bateria + alto-falante é apertado;
   o alto-falante é o candidato natural a sair para o dock. O carregador da XIAO
   já está na própria placa e não ocupa um módulo extra.
3. **Base fina:** ~9 mm não comporta 18650; o dock é bom para contatos e para o
   alto-falante, não para bateria grande.
4. **Dobradiça e braço:** o mecanismo ocupa o fundo e limita o recorte USB-C e a
   saída de cabos.
5. **Alça de cordão:** atravessa a parte superior; não conflita com a tela, mas
   define o ponto de saída de cabos.
6. **Botões:** ignorados agora; reservar folga mecânica para depois.

---

## Matriz de Compatibilidade e Adaptações de Hardware

### Matriz

Legenda: **OK** = cabe com folga; **Ajustado** = cabe com cuidado ou pequena
adaptação; **Não** = não cabe sem mudar o corpo/dock.

| Componente | Dimensão principal | Puck (Ø int. 47–53 mm; prof. 10–16 mm) | Dock/base (60–70 × 8–12 mm) | Decisão/adaptação |
|---|---|---|---|---|
| ESP32-S3-DevKitC-1 | 62,74 × 25,4 mm | **Não** (62,74 > Ø) | Ajustado (comprimento cabe; altura/headers apertam) | Mover para o dock ou trocar por XIAO/PCB própria |
| XIAO ESP32S3 | 21 × 17,8 mm | **OK** | OK | **Recomendado** para o puck; refazer pinagem |
| Display ST7789V2 (módulo) | 31,5 × 39,0 mm | **Ajustado** (diagonal 50,1 mm) | — | Máscara redonda corta os cantos; UI precisa prever |
| Display GC9A01 1,28" | ~36–40 mm (módulo redondo) | **OK** (se ≤ 40 mm) | — | **Combina com a abertura redonda** |
| Microfone INMP441 | 14 × 14 mm | **OK** | OK | Manter |
| Amp MAX98357A | ~19 × 18 mm | **OK** | OK | Manter no puck ou mover |
| Alto-falante 8 Ω 3 W | Ø 28–36 mm × 5–8 mm | **Ajustado** | OK | Se faltar altura, mover para o dock ou usar Ø 20–28 mm |
| Carregador TP4056 | ~25 × 19 mm | **OK** | OK | Dissipação: longe da bateria/tela |
| Carregador BQ24074 (módulo) | ~25 × 20 mm | **OK** | OK | Só se recarga rápida + boost 5 V; a XIAO já tem power-path |
| Bateria 603450 | 6 × 34 × 50 mm | **Não** (diagonal 60,5 > Ø int. 50–53) | Não é o local | Só na bancada, fora do puck; no produto, 603040 |
| Bateria 603040 | 6 × 30 × 40 mm | **Ajustado** (diagonal 50; folga ~1,5 mm em Ø 53) | Não é o local | **Bateria do puck**; medir a célula e prever inchaço |
| Bateria 103450 | 10 × 34 × 50 mm | **Não** (diagonal 60,5 > Ø 50–53) | Não | Exige puck de 67–68 mm; descartada para o modelo |
| Bateria 18650 NCR18650B | 18,5 × 65,3 mm | **Não** | **Não** (base fina) | Só em corpo maior ou dock com bay ≥ 20 mm |
| Contatos pogo/USB-C | 2–4 pinos | — | **OK** | Dock passivo; pogo 5 V/GND opcional |

### Gargalos e adaptações práticas

1. **Comprimento da DevKitC-1 vs. puck.** A placa tem 62,74 mm e não cabe em um
   círculo interno de 47–53 mm. **Solução A:** XIAO ESP32S3 (21 × 17,8 mm) no
   puck. **Solução B:** DevKitC-1 no dock, ligada ao puck por cabo flexível.
   **Solução C:** PCB própria com o módulo ESP32-S3-WROOM-1.
2. **Formato da tela.** O modelo pede tela redonda. **Solução A:** GC9A01 1,28"
   (240 × 240) e refazer a UI. **Solução B:** manter ST7789V2 atrás de uma
   máscara redonda, aceitando cantos cortados e UI adaptada.
3. **Bateria no puck.** A 603450 **não cabe** no Ø interno de 50–53 mm
   (diagonal 60,5 mm); usar a **603040** (diagonal 50 mm) no puck de Ø 60 mm ou
   aumentar o puck para 67–68 mm. A 18650 fica para um corpo maior.
4. **Altura interna.** Tela (~2,5 mm) + PCB/XIAO (1,6 mm + componentes) +
   bateria (6 mm) + folga (~1,5 mm) = ~11,6 mm; o alto-falante (3–5 mm) precisa
   ser distribuído lado a lado, não empilhado. Se não fechar em 20 mm, mover o
   alto-falante para o dock.
5. **Carga e USB-C.** Decisão D4: usar o carregador/power-path integrado da XIAO
   (~100 mA, ~8 h para 800 mAh). O BQ24074 fica arquivado como alternativa para
   recarga rápida, mas exigiria *boost* 5 V. O dock é passivo e pode ter 2
   contatos pogo (5 V/GND) no futuro.
6. **Calor.** A carga de 100 mA na XIAO é de baixa dissipação; ainda assim,
   afastar a bateria e a tela do regulador/carregador e testar a carcaça. Se o
   BQ24074 voltar, a 500 mA dissipa ~0,4 W e a térmica precisa ser medida.
7. **Botões.** Ignorados nesta fase; reservar 6–8 mm de folga lateral para os
   táteis quando o modelo for detalhado.
8. **Fixação.** O modelo mostra dobradiça/braço; prever bossas de parafuso M2/M2,5
   e pelo menos dois pontos de fixação da PCB, além de guias para a bateria.

---

## Próximos Passos e Pendências Técnicas

### Decisões registradas (ver `hardware/DECISOES.md`)

1. **Bancada vs. produto:** validar a eletrônica na DevKitC-1 antes do puck.
2. **Tela:** GC9A01 no produto; ST7789V na bancada.
3. **Placa:** XIAO no puck; DevKitC-1 na bancada.
4. **Bateria:** 603040 no puck; a 603450 não cabe e fica só na bancada.
5. **Carga:** carregador/power-path integrado da XIAO; TP4056 só na bancada.
   BQ24074 arquivado para uma futura recarga rápida.
6. **Puck/dock:** Ø 60 × 22 mm; dock passivo.
7. **3D:** toda cota em `hardware/mecanica/DIMENSOES.md`; datasheet oficial ou
   medição, nunca escala do JPEG.

### Tarefas técnicas

- [ ] Medir com paquímetro as peças reais (DevKitC-1, XIAO, módulo de tela,
      TP4056, 603450 da bancada e 603040 do produto) e substituir as estimativas
      em `hardware/mecanica/DIMENSOES.md`.
- [ ] Criar um mockup de papelão/cartão do puck (Ø 60 mm × 22 mm) para teste de
      encaixe antes de modelar.
- [ ] Modelar o puck e o dock em Blender/FreeCAD, com abertura de tela, alça,
      dobradiça, recorte de carga e bossas de fixação.
- [ ] Definir o ponto de entrada de carga (USB-C no puck ou pogo no dock) e o
      caminho dos cabos.
- [x] Confirmar no datasheet da XIAO se a carga LiPo é integrada e se os GPIOs
      restantes atendem I2S + SPI + botões. Carga confirmada (D4); orçamento de
      GPIO ainda é gate (D2).
- [ ] Confirmar o diâmetro real do módulo GC9A01 (PCB redondo vs. quadrado).
- [ ] Se a fonte primária da bateria for obrigatória, obter datasheet da 603450
      com o vendedor ou trocar por LiPo de marca.
- [ ] Atualizar a BOM do produto e a tabela de alternativas do LaTeX com o
      resultado desta matriz. **Parcial:** alternativas e nota de bancada já
      revisadas; falta uma BOM própria e cotada do produto compacto.
- [ ] Inserir as duas pranchas de referência no LaTeX como figuras ilustrativas
      (com legenda dizendo que são referências, não o modelo final).
- [x] Recompilar o LaTeX e conferir 0 erros / 0 overfull: **31 páginas** em
      12/12, apenas underfull benignos.

### Pendências e riscos

| Pendência | Impacto | Como resolver |
|---|---|---|
| Sem malha 3D | Medidas só estimadas | Modelar a partir das pranchas |
| Módulo GC9A01 redondo vs. quadrado | Pode não caber no vão de 56 mm | Medir o módulo comprado antes do mockup |
| 603450 não cabe no puck | Bateria menor ou puck maior | Usar 603040 ou puck 67–68 mm |
| 18650 não cabe no puck | Autonomia menor no formato compacto | Dock com bay ou corpo maior |
| Altura interna curta | Componentes não fecham | Distribuir speaker lado a lado ou movê-lo para o dock |
| Datasheet da 603450 ausente | Falta de fonte primária | Pedir ao vendedor ou trocar |
| Calor do carregador | Risco térmico no puck | Carregador da XIAO; BQ24074 só com boost e teste |

### Contexto mínimo para o Claude continuar

- **Objetivo:** fechar a mecânica do puck redondo + dock dobrável e reconciliar
  com a eletrônica existente (ESP32-S3, tela, I2S, carregador da XIAO, LiPo
  603040 no produto; TP4056 + 603450 na bancada).
- **Restrições:** uso pessoal; sem compras novas por enquanto; sem firmware
  implementado; documentação em LaTeX é a fonte oficial.
- **Arquivos-chave:** `latex/secoes/04-hardware.tex` (BOM e alternativas),
  `latex/secoes/05-software.tex` (`sec:ponte` e `sec:extensoes`),
  `latex/secoes/06-produto.tex` (energia, mobilidade, dimensões),
  `hardware/datasheets/LEIA-ME.md`, `hardware/modelo/`,
  `hardware/DECISOES.md`, `hardware/mecanica/DIMENSOES.md`,
  [[RELATORIO-PESQUISA]].
- **Não fazer:** usar o cofre `HACKIES 2026`; inventar medidas ou datasheets;
  tratar o robô da prancha de expressões como malha física.
- **Primeira entrega esperada:** lista de decisões (tela, placa, bateria, carga)
  + malha 3D inicial em escala + BOM revisada.


## Atualização 2026-12-15 (modelo 3D)

- Placa Waveshare refeita do **STEP oficial** com a foto oficial como textura; sem headers a espessura é 6,7 mm (7,9 com eles). Variante completa do puck em `hardware/mecanica/modelo3d/variante_T6.7/` (H 15,4).
- Microfone: flex com as cotas oficiais da TDK AN-000088. Bateria: modelada pela foto do vendedor, achado de **~52 mm de comprimento com PCM em fita** (risco de não caber no Ø interno ~56 mm).
- Pinagem lida do esquema V1.1 (anexo de `hardware/esquema/ESQUEMA.md`). Pendentes: pino 1 físico de H1/H2; refazer 3 toques fio×fio; medir a célula real.
