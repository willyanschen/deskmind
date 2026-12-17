---
title: "DeskMind — Projeto da carcaça (puck + dock dobrável)"
aliases:
  - Projeto da carcaça
tags:
  - deskmind
  - hardware
  - mecanica
  - carcaca
projeto: DeskMind
status: aprovado (Ø60×22); layout principal v0.4 (placa Waveshare), a validar por espessura e RF
atualizado: 2026-12-14
fontes:
  - hardware/modelo/dock/modelo-dock.jpeg
  - hardware/datasheets/placas/xiao-esp32s3.pdf
  - hardware/mecanica/DIMENSOES.md
  - hardware/mecanica/layout-v01/layout_v01.py
---

# DeskMind — Projeto da carcaça (v0.4)

**Status: Ø60 × 22 aprovado pelo usuário em 2026-12-14** e registrado em [[DECISOES]] (D6) e
[[DIMENSOES]]. O usuário não vai medir as peças: as cotas vieram de datasheets, STEP e
anúncios (fontes em DIMENSOES); o que segue `TBD` está marcado. O teste de RF fica a cargo do usuário.
O layout é verificado por script (`layout-v01/layout_v01.py`); as vistas de topo estão em
`layout-v01/topo_R.svg` (proposta) e `topo_M.svg` (D6 atual).

## 1. O que entendi do modelo (imagem de referência)

A prancha `modelo-dock.jpeg` serve para forma e estilo, **nunca para escala**:

- **Puck redondo** em pé: tela circular com moldura escura em volta, corpo branco fosco.
- **Alça de cordão** no topo (12 horas).
- **Botões no lado direito** do puck (três na imagem; o projeto tem dois: PTT e Mute).
- **Suporte dobrável:** base plana + braço em "A" com dobradiça no fundo. Aberto, o puck
  fica inclinado para trás (~65–70°, estimativa do handoff). Fechado, tudo vira uma pilha
  plana com o puck por cima.
- **Vista traseira:** o puck tem a face traseira aberta ao vão do braço, o que permite saída
  de som para trás.

## 2. Resultado principal: Ø58 × 20 não fecha; Ø60 × 22 fecha (verificado por script)

| Item | Opção M: D6 atual (Ø58×20, parede 2,5) | Opção R: proposta (Ø60×22, parede 2,0) |
|---|---|---|
| Ø interno × altura interna | 53,0 × 15,0 | 56,0 × 18,0 |
| XIAO na camada traseira | **falha** (−0,7 mm à parede) | ok (+0,8) |
| Antena FPC de 17,5 mm na parede | **falha** (altura 15,0) | ok (18,0), 3,9 mm da bateria |
| Pilha (4 folgas + XIAO 5,0 + bat. 6,5 + tela 2,5) | **16,0 > 15,0** | 16,0 ≤ 18,0 (**sobra 2,0**) |
| Speaker e mic | falham | ok |
| Resultado | **NÃO FECHA** | **FECHA**, com as hipóteses da seção 3 |

Por que R: +2 mm de diâmetro e +2 mm de altura são o menor ajuste que acomoda a antena na
parede (A-01), tela de até 2,5 mm de espessura e uma sobra de 2 mm para fios e espuma.
Se a espessura real da tela for ≤ 2,0 mm e a antena passar no teste de RF em outra posição,
a opção M pode voltar a ser viável. O puck de 60 mm ainda é pequeno frente à imagem de
referência.

> **Layout principal: v0.4 (§3.3, placa Waveshare).** O v0.3 (§3.2) e o v0.2 abaixo (antena embaixo, som lateral) fica como
> alternativa de fallback caso o teste de RF desaprove a antena na direita. Vista de topo do v0.3:
> `layout-v01/topo_v03.svg`.

## 3. Layout interno v0.2 (opção R, aprovada)

**Coordenadas:** X à direita de quem olha a tela; Y para cima com o puck em pé; Z da face
traseira externa (z = 0) para a tela. *Diverge do texto de `DIMENSOES.md`*; unificar antes do Blender.

Pilha em Z (mm, interna 19,0): XIAO 5,0 + bateria 6,5 (6,0 + 0,5 de inchaço) + tela 5,1 +
4 folgas de 0,5 = 18,6; **sobra 0,4**. Folga pequena: a espessura da tela vem do STEP da
Waveshare (estimativa, não cota rotulada). Se a tela real for mais grossa, o puck sobe para 23.

**Direção do som (escolha minha): lateral, para a direita (3 horas).** Motivo: o puck fica em
pé no dock; o som traseiro bate na mesa/braço do dock e o corpo faz sombra acústica, e o
frontal não tem espaço (tela ocupa a face e a antena fica embaixo). O SP-1511S-2 (15 × 11 ×
2,85; banda 200 Hz–3,4 kHz, ótima para voz) fica em pé junto à parede direita com a porta
voltada para fora e junta de espuma; grelha de furos Ø1,0 na parede. Os botões ficam acima e
abaixo dele. Não medi acústica: é uma escolha de projeto a ouvir no protótipo.

| Componente | Posição (x, y) e envelope (mm) | Camada | Fonte | Estado |
|---|---|---|---|---|
| Bateria 603040 | (−2; 0); 31 × 41 com inchaço | média | varejo | provisório |
| Placa Waveshare ESP32-S3-LCD-1.28 | (0; 0); Ø36,5; USB-C à esquerda (270°) | frontal | wiki Waveshare | espessura `TBD` |
| Amp MAX98357A Adafruit | (0; 0); 19,4 × 17,8 × 3,0 | traseira | Adafruit | provisório |
| Speaker SP-1511S-2 | (0,0; 23,75); 15 × 2,85, som para cima | todas | DigiKey | provisório |
| Mic ICS-43434 (flex) | parede a −120°, raio 26,0; 6,2 × 1,3 | todas | TDK AN-000088 | espessura estimada |
| PTT B3F-1000 | parede a 55°, raio 24,5; 6 × 4,3 | todas | Omron | provisório |
| Mute B3F-1000 | parede a −63°, raio 24,5; 6 × 4,3 | todas | Omron | provisório |
| Antena cerâmica da placa | borda oposta ao USB-C (suposta) | frontal | — | hipótese (RF) |
| USB-C | abertura 13,8 de largura na parede esquerda, y = 0 | — | wiki Waveshare | altura e z `TBD` |
| BOOT/RESET | sob a bateria; sem furo na tampa | — | esquema Waveshare | gravar por USB (não testado) |
| Alça | furo Ø3,5 a 160° | — | projeto | projeto |

Script (`layout-v01/layout_v01.py`, `itens_v04`): **v0.4 fecha** com T ≤ 7,5 (folgas à parede ≥ 0,57 mm; mic é
o mais justo; nenhuma sobreposição; antena suposta a 4,8 mm da bateria no plano, limite de RF por testar).
**M (Ø58×20) falha.** Parafusos: bossas livres em 40°, 130°, 195° e 335° (r = 27; v0.5). As linhas da XIAO (v0.2/v0.3)
ficam só nos scripts como alternativa.

### 3.1 Posições alternativas da antena (varredura do script)

`antena_alternativas()` em `layout_v01.py` gira o arco de 37,4 mm pela parede (corda a 1,0 mm
da parede interna) e mede, no plano, a distância à bateria e a qualquer peça (0° = topo, horário).

- **Só a parede inferior (180°–195°) fica livre de peças**, a ~1,3–1,4 mm da bateria.
- **Direita (90°) e esquerda (270°)** afastam a antena da bateria (~5,7 mm), mas hoje colidem com o
  speaker e os botões (direita) ou com a XIAO e a USB-C (esquerda).
- **Topo e diagonais** colidem com mic, botões, speaker ou XIAO (0 mm).
- Leitura: a 603040 ocupa quase todo o disco, então a distância à bateria só sobe com rearranjo.
  Alternativa a avaliar: antena na parede direita, speaker e botões migrando para o topo/baixo.
  É análise geométrica; o efeito real em RF depende do teste.
- **Modelagem:** prever fixação da antena na parede inferior (padrão) e uma segunda opção na
  direita; o cabo de 80 mm e o U.FL permitem trocar sem refazer a placa.

### 3.3 Layout v0.4 — placa Waveshare ESP32-S3-LCD-1.28 (principal desde 2026-12-14)

`verifica_v04()` em `layout_v01.py`. A placa Ø36,5 (R 18,25) com a tela Ø32,4 ocupa a camada da frente,
centrada; **USB-C à esquerda** (saliência ≈ 3,0 mm além do círculo, 12,81 de largura, a 5,8 mm da parede).
Camadas em Z, de trás para a frente: tampa · amp 3,0 · bateria 6,5 · placa+tela `T` · janela.

- Bateria 603040 em (−2, 0): folga à parede 1,05 mm; amp atrás da bateria (cabe de sobra).
- Speaker (topo), PTT (topo), Mute e mic em flex (embaixo) como no v0.3: folgas 0,57–0,83 mm.
- **Antena cerâmica da placa**: posição **`TBD`**; suposta na borda oposta ao USB-C (direita) a
  4,8 mm da borda da bateria no plano (camadas diferentes em Z). Precisa do teste de RF.
- **Espessura máxima da placa com a tela: 7,5 mm** (19,0 − 3,0 − 6,5 − 4 × 0,5). **Valor real não encontrado.**
- BOOT/RESET ficam na face dos componentes, atrás da placa, sob a bateria: sem furo na tampa.
  Gravar pela USB (o esquema tem o auto-reset do CH343P; **não testado**) ou abrir a tampa.
- O v0.3 (XIAO + módulo) fica como fallback documental. Antena FPC, U.FL e pads BAT± saem do projeto.

### 3.4 Espessura da placa Waveshare desconhecida: projeto paramétrico (decidido em 2026-12-14)

O usuário não pode comprar a placa antes de fechar o projeto. Solução: **`T` (espessura da placa com a tela) é
parâmetro**, e o puck tem um **anel espaçador** entre a frente e a traseira.

- Limite: `T máx = H − 14,5 mm` com o amp atrás da bateria (`H − 11,5` com o amp fora da pilha); `H` = altura externa.
- Modelo base H = 22 mm (T máx 7,5). Anel de 0 a 4 mm, impresso só depois de medir a placa.
- Regra de decisão ao medir: T ≤ 7,5 → anel 0 · ≤ 9,5 → anel 2 · ≤ 11,5 → anel 4 · acima → v0.3 (XIAO) ou CI do amp nu.
- Fechar já: Ø60, janela Ø32,4, speaker, botões, mic, USB-C. Fica em aberto: `T`, a antena cerâmica e o RF.
- Dock: a pilha fechada vai de ≈ 30 mm (anel 0) a ≈ 34 mm (anel 4).
- Pergunta a enviar à Waveshare: sales@waveshare.com (endereço informado pelo usuário, não verificado por mim) ou https://www.waveshare.com/contact_us (link da wiki). Assuntos: espessura total, R3 (ISET) e pino 1 do P1.

### 3.2 Layout v0.3 (antena na parede direita) — fecha no script

`verifica_v03()` em `layout_v01.py`. Usa o mic em flex da TDK (EV_ICS-43434-FX, AN-000088, Fig. 3):
cabeça ~6,2 × 3,5 mm com cauda de 25 mm, no lugar do breakout Adafruit de 16,5 × 12,7.

| Peça | Posição (x, y) | Folga à parede |
|---|---|---|
| Antena FPC | parede direita (90°), a **5,7 mm da bateria** | — |
| Speaker SP-1511S-2 (som para cima) | (0,0; 23,75) | 1,73 (era 0,74) |
| PTT | 55°, parede direita alta | 1,18 (era 0,75) |
| Mic flex na parede esquerda | −120°, raio 26,0 | 1,17 (era 0,57) |
| Mute | −63°, parede esquerda alta | 1,18 (era 0,83) |

Sem sobreposição. Alça Ø3,5 movida para 155° (parte de baixo à direita), onde não há peça nem
antena por perto; o topo agora é do speaker e do PTT. **Limites:** o mic em flex precisa de ZIF de 6 vias (Molex 0527450697, passo 0,5)
ou de fios soldados; a cabeça do flex mede ~6,2 × 3,5 e espessura total `TBD` (chip 0,98 + flex 0,3);
o flex de avaliação é peça de bancada (DigiKey/Farnell), não confirmei estoque nem preço. Som para
cima e RF não foram testados.

## 4. Posição dos botões (v0.4; corrigido em 2026-12-14)

**v0.5: PTT a 55° (direita, no alto) e Mute a −63° (esquerda, no alto), cada um apontando para fora; mic a −120°.** Nada fica na parede de baixo, que encosta na base do dock aberto, e o PTT saiu de ao lado do speaker (que subiu para o centro do topo).
A versão anterior (lado direito, 3 horas) não vale mais: na v0.4 o lado direito é da antena cerâmica
(suposta) e o espaço do topo/fundo é o que sobra depois da bateria e da placa.

- Botões diferentes ao tato (um maior e oval, outro redondo), em lados opostos: ~46 mm entre centros.
- Afastados da USB-C (esquerda) e do mic (embaixo, no centro).
- O PTT a 55° fica a ~35° da região suposta da antena (90°): botão de metal pequeno, mas **testar no RF** (condição R3 do roteiro). A antena é hipótese.
- Os táteis ficam numa mini-PCB presa na parede, ligados a GPIO15 (PTT) e GPIO16 (Mute).
- A imagem de referência tem botões no lado direito e um terceiro botão: **não é seguida** nesta versão.

## 5. Abrir sem quebrar (manutenção, v0.4)

**Conceito: só a tampa traseira abre; nada é colado.**

1. **Corpo único:** frente + parede lateral numa só peça (janela da tela, furo do mic, abertura da USB-C,
   grelha do speaker, furos dos botões, alça). A **tampa traseira** é um disco com lábio de centragem de 1,0 mm
   (folga radial 0,15 e entalhes nas bossas), de modo que os parafusos não sofrem cisalhamento.
2. **4 parafusos M2 × 4** (4 + A com o anel) em **insertos roscados de latão** (aquecidos), em bossas Ø5,5
   fundidas à parede, em r = 27 mm nos ângulos **40°, 130°, 195° e 335°** (folga ≥ 0,5 mm a todas as peças, pelo
   script). Furo do inserto Ø3,2 com 4,5 mm de profundidade; inserto M2 típico Ø3,6 × 3,0 `[web: Accu, QIDI]`;
   confirmar no inserto comprado e imprimir um teste.
3. **Ordem de desmontagem (chave Phillips pequena):** tampa → amp (breakout, atrás da bateria) →
   desconectar a bateria no MX1.25 da placa → bateria → placa+tela. **BOOT/RESET ficam sob a bateria**, sem furo
   na tampa: gravar pela USB (auto-reset do CH343P, não testado) ou abrir a tampa.
4. **Placa Waveshare:** sem furos de fixação conhecidos (o desenho da wiki não mostra); **TBD** (confirmar na peça).
   Proposta: bolsão em volta da placa Ø36,5 com 2 travas flexíveis e espuma fina; a tela fica contra a janela.
5. **Tela:** faz parte da placa; para trocar a tela, troca-se a placa. Anel de retenção com 2 × M2: **não modelado**.
6. **Bateria:** sem guias nos cantos (não cabem, r > 26); calço de espuma de 1 mm e fita; conector MX1.25 da
   placa, trocável sem solda (cabo com o conector certo, polaridade conferida).
7. **Alívios:** os 2 rasgos de alavanca de 1,0 mm na borda da tampa **não foram modelados**; cantos internos com
   raio ≥ 0,5 mm e parede de 2,0 mm (FDM, 5 perímetros com bico 0,4). Sem encaixe por pressão como única fixação.
8. **Vedação:** sem vedação no MVP. Se quiser anti-poeira, junta de TPU de 0,5 mm no lábio.

## 6. Dock dobrável (abrir para apoiar, fechar para levar)

**Princípio:** o dock é passivo e fica permanentemente articulado ao puck. A antena, o
cabo U.FL e a eletrônica ficam todos no puck, então **nenhum fio cruza a dobradiça**.
Aberto, o puck apoia inclinado; fechado, o braço e a base dobram sob ele numa pilha plana.

| Parâmetro | Valor | Origem |
|---|---|---|
| Base | 60–70 × 60–70 × 6–8 mm | docs/01 (estimativa do JPEG, ±15–20%) |
| Inclinação aberta | 65–70° | docs/01 (estimativa) |
| Pilha fechada | puck 22 + braço + base ≈ 36–40 mm | `[Estimativa]` |
| USB-C | na lateral esquerda do puck, livre do dock aberto e fechado | este projeto |
| Pogo 5 V/GND (opcional) | **cruzaria** a dobradiça; evitar no MVP | D6 |

**Cinemática proposta (script `layout-v01/dock_cinematica.py`, geometria 2D; sem teste físico):**

- O puck é articulado na borda frontal da base por **duas orelhas na base, duas abas redondas no puck e dois tocos de pino Ø2** (eixo a 3,6 mm acima da face traseira, para a aba não bater na base ao abrir).
  Aberto, forma θ ≈ 65–70° com a base. Fechado, deita sobre a base com a tela para cima.
- Uma **escora** articulada na face traseira do puck, a *a* mm da dobradiça, com o pé deslizando
  numa fenda da base. Aberto: L² = a² + b² − 2·a·b·cos θ. Fechado: pé em b = a + L.
- **Valores do CAD com a dobradiça (`cad_dock_v05.py`, 2026-12-14):** a = 20, pé aberto b = 35, θ = 67,5°, pé no canal
  (5,5 mm de profundidade) → **L = 31,9 mm** entre os furos (escora de 10 mm de largura, com garfo, pontas redondas e pino Ø2), pé fechado a **51,9 mm** (canal de 12 mm de largura, de 15 a 57, na base de 65; rebaixo de 1,3 mm trava o pé aberto).
  Sem interferência puck × base, escora × base, escora × puck nas duas poses. Topo do puck aberto: **≈ 74 mm** do chão.
  As contas anteriores (L = 33, depois 34,5 mm) ignoravam a dobradiça real e ficam só como histórico; a de 34,5 mm
  valia para o eixo na aresta do puck, que **não** funciona (a aba bate na base). Furo Ø2,2 e pino Ø2 da escora estão modelados; só a folga de impressão não foi testada.
- **Pilha fechada ≈ 30 mm** (base 8 + puck 22) com a escora num rebaixo da base; antes eram 36–40
  (estimativa). Pino de pivô na traseira do puck exige bolsões na base.
- Rebaixo de 1,3 mm no piso do canal trava o pé na posição aberta (modelado, não validado). Dobradiça: pino Ø2 mm em furo Ø2,2 (folga 0,1 por lado, estimativa).
- A USB-C na lateral esquerda fica livre com o puck aberto; **fechado ela encosta na borda da
  base** (base 65 larga contra puck 60): prever recorte na base se quiser carregar fechado.
- Base 65 × 65 × 8 e θ vêm do JPEG (±15–20%): continuam estimativas.

## 7. Decisões e pendências

- **Resolvido (2026-12-14):** Ø60 × 22 aprovado; som lateral à direita (escolha delegada a mim); o
  usuário não mede, então vale o que há em datasheet/STEP/varejo.
- **Com o usuário:** teste de RF da antena na parede inferior ([[folha-medicao-mockup]] §3).
- **Abertas:** espessura real da tela (5,1 estimada), 603040 (sem datasheet), espessura do
  breakout do mic, altura z da abertura USB-C. A cinemática do dock está verificada no CAD (interferência zero), sem teste físico.

## 8. Limites e fontes

- O script verifica geometria 2D por camada e a pilha; **não** simula RF, acústica, calor,
  tolerância de impressão nem cinemática do dock.
- Dimensões de tela, speaker e insertos vêm de busca na web, não de desenho oficial:
  [Waveshare 1,28" (contorno 40,4 × 37,5, Φ37,5, área ativa Φ32,4)](https://www.waveshare.com/wiki/1.28inch_LCD_Module),
  [Soberton SP-2014F, 20 × 14 × 3,5 mm](https://www.digikey.ca/en/products/detail/soberton-inc/SP-2014F/21556000),
  [insertos M2, furo 3,2 mm (Accu)](https://accu-components.com/us/brass-threaded-inserts/985938-HTFBI-M2-BR),
  [guia de insertos (QIDI)](https://qidi3d.com/blogs/guides/heat-set-inserts-3d-prints).
  A espessura do módulo Waveshare (5,1) foi derivada dos pontos do STEP baixado da wiki
  (`0508.stp`), não de uma cota rotulada.
