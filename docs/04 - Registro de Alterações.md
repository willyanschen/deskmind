---
title: "DeskMind — Registro de Alterações"
aliases:
  - Registro de Alterações DeskMind
  - Changelog DeskMind
tags:
  - deskmind
  - changelog
  - agentes
projeto: DeskMind
status: em-andamento
atualizado: 2026-12-14
---

# DeskMind — Registro de Alterações

Histórico obrigatório de alterações feitas por **OpenCode, Claude Code, Codex**
ou qualquer pessoa que edite o projeto. Serve para revisão, Git e ajuda externa.

## Regra para todos os agentes

1. **Toda alteração** em código, documentação, LaTeX, hardware, Skills ou
   configuração deve gerar uma entrada aqui antes de encerrar a tarefa.
2. Adicione a entrada **no topo**, logo depois desta seção; não apague nem
   reescreva entradas antigas.
3. Use data ISO (`AAAA-MM-DD`), nome do agente e uma lista objetiva de arquivos.
4. Registre a verificação feita: compilação, links, testes, páginas do PDF ou
   “não testado”.
5. Se a tarefa foi só leitura/auditoria, registre mesmo assim com
   “sem alterações”.
6. **Nunca** registre chaves, tokens, senhas, `.env` ou dados pessoais.
7. Se o Git já existir, confira antes de registrar:

```powershell
git status --short
git diff --stat
```

8. Sem Git, liste os arquivos que a sessão realmente tocou. Não invente arquivos
   alterados.

## Template

```text
## AAAA-MM-DD — Agente

- **Tarefa:**
- **Arquivos:**
- **Verificação:**
- **Pendências:**
```

## Registros

### 2026-12-14 (continuação) — Claude Code — aprovação do puck Ø60×22 e dados de datasheet

- **Tarefa:** aplicar a aprovação do usuário (Ø60×22), buscar dados em datasheet no lugar de medição, escolher a direção do som.
- **Arquivos alterados:** `hardware/DECISOES.md` (D6, D3, D5, gate, puck, alto-falante), `hardware/mecanica/DIMENSOES.md` (linhas de tela Waveshare, amp Adafruit, mic Adafruit, SP-1511S-2, B3F-1000, puck), `hardware/mecanica/PROJETO-CARCACA.md` (v0.2, som lateral), `hardware/mecanica/layout-v01/layout_v01.py` e `topo_M.svg`/`topo_R.svg`, `hardware/esquema/ESQUEMA.md`, `hardware/mecanica/BRIEFING-3D.md`, `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/00 - Início.md`, `docs/01 - Handoff 3D e Baterias.md`, `docs/RELATORIO-PESQUISA.md`, `latex/secoes/01, 02, 04, 06 (.tex)`.
- **Verificação:** `layout_v01.py` executado (R fecha, M falha). **LaTeX não compilado**: o PDF segue com Ø58×20 até a próxima compilação. Espessura da tela (5,1), 603040, SP-1511S-2 (fo, SPL) e B3F vêm de STEP/varejo/cópia arquivada, não de PDF oficial. SVGs regenerados e válidos (v0.2).
- **Também:** nota de atualização no topo de `auditoria-hardware.md`, `encaixe-eletronico-3d.md`, `alternativas-hardware.md`, `folha-medicao-mockup.md` e `03 - Auditoria e Skills.md` (corpo mantido como histórico).
- **Antena:** `layout_v01.py` ganhou `antena_alternativas()`; resultado em `PROJETO-CARCACA.md` §3.1 (só a parede inferior está livre; direita afasta 5,7 mm da bateria mas exige mover speaker e botões).
- **Layout v0.3 (antena direita):** `verifica_v03()` em `layout_v01.py`; §3.2 de `PROJETO-CARCACA.md`. Fecha com Mute, usando o mic em flex TDK (AN-000088, linha nova em `DIMENSOES.md`).
- **Layout principal passou a v0.3:** `topo_v03.svg` gerado; v0.2 mantido como fallback; alça movida para 155°.
- **Dock:** cinemática (escora com pé em fenda) em `PROJETO-CARCACA.md` §6 e `layout-v01/dock_cinematica.py`; pilha fechada ≈ 30 mm.
- **Alternativas:** `docs/alternativas-hardware.md` P-08 (placa Waveshare ESP32-S3-LCD-1.28, cotas lidas da imagem da wiki e GPIO do esquema oficial); `hardware/DECISOES.md` D2 marcada "em revisão". Não substituí a XIAO: faltam espessura e ajuste da carga.
- **Custo da troca:** comparação em P-08 (XIAO + tela ≈ US$ 20–22,5 contra US$ 15,99); BOM do produto segue sem cotação.
- **Troca de placa (a pedido do usuário):** XIAO + módulo de tela → Waveshare ESP32-S3-LCD-1.28. Alterados: `hardware/DECISOES.md` (D1, D2, D4, nota de revisão), `hardware/mecanica/DIMENSOES.md`, `PROJETO-CARCACA.md` §3.3, `layout_v01.py` (`verifica_v04`), `docs/alternativas-hardware.md` P-08, `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/00 - Início.md`. **Não propagado:** LaTeX (`04-hardware.tex`, `06-produto.tex` etc.), `docs/auditoria-hardware.md` e demais históricos. **Depois:** LaTeX atualizado sem compilar (`01-fundamentos`, `02-requisitos`, `04-hardware`, `06-produto`, `07-referencias` com `\bibitem{waveshare128}`, `diagramas/arquitetura.tex`); compilado depois, a pedido do usuário: 2 passagens, 31 páginas, sem erros, sem overfull e sem citação ou referência indefinida no `.log`. `hardware/esquema/ESQUEMA.md` reescrito para a placa Waveshare (energia, pin map com GPIO do esquema oficial, carga, conectores, gates). Espessura máxima da placa com a tela: 7,5 mm (real: não encontrada).
- **Esquema da Waveshare lido (imagem):** ISET é o R3 (160 kΩ = 1 A; tabela do esquema 82 kΩ = 2 A, 66 kΩ = 2,5 A), não o R15 da wiki; P1 pino 1 = VBAT; divisor de bateria no esquema é 100 kΩ/100 kΩ (a wiki diz 200 kΩ/100 kΩ). Atualizados `ESQUEMA.md`, P-08 e `06-produto.tex` (LaTeX não recompilado depois desta edição). Espessura da placa: **continua não encontrada** (sem desenho 3D público achado).
- **Espessura da placa Waveshare:** projeto paramétrico com anel espaçador (`PROJETO-CARCACA.md` §3.4); mensagem ao suporte da Waveshare redigida (não enviada por mim).
- **Criado** `hardware/mecanica/PARAMETROS-CARCACA.md` (cotas fechadas e em aberto da v0.4, bossas M2 a 55°/135°/245°/305°, alça a 160°, via varredura de ângulos no script); link em `docs/00`. Sem modelagem 3D, sem Blender.
- **Gabaritos 1:1 do mockup** (`hardware/mecanica/mockup/*.svg`, script `layout-v01/gabaritos.py`; SVG validados, impressão não testada); nota em `docs/folha-medicao-mockup.md`.
- **Blender executado a pedido do usuário** (`blender -b`): `hardware/mecanica/modelo3d/blockout_v04.py` gerou `.blend`, `.stl`, relatório de encaixe e render de topo. T = 7,5: aprovado; T = 9,0: reprovado (−1,0 mm). Janela Ø33,4 conferida por raycast. Critério de 1 mm do briefing não atendido; sem STEP. `BRIEFING-3D.md`: convenção de eixos atualizada.
- **Dock no Blender** (`modelo3d/dock_v04.py`, `deskmind_dock.blend`, `dock_relatorio.md`, `render-dock-lateral.png`): a 1ª execução reprovou (escora de 33 mm ignorava o canal da base); corrigido para L = 34,5 mm e pé fechado a 54,5 mm em `dock_cinematica.py`, `gabaritos.py` e §6 do projeto; reexecução aprovada (sem interseção puck×base nas duas poses). Topo do puck aberto ≈ 72 mm.
- **Blockout ampliado** (`modelo3d/blockout_v04.py`): tela como objeto próprio (espessura 1,8 estimada), 4 parafusos M2×4 com cabeça rebaixada, lábio da tampa com entalhes nas bossas, anel espaçador (A > 0; parafuso 4 + A), relatório com fonte e estado por sólido e checagem simples de imprimibilidade. Testado T = 7,5/A = 0 e T = 9,5/A = 2: aprovados. **Não feito:** guias da bateria (não cabem nos cantos; usar espuma), entalhes de alavanca, dobradiça/pino do dock, fatiamento, STEP.
- **Criado** `docs/roteiro-teste-placa-rf.md` (medir T, carga com troca do R3, teste de RF R0–R4, conferência de GPIO); critério de 6 dB e 330–400 kΩ marcados como estimativas; link em `docs/00`. Nada foi testado.
- **Correção de textos desatualizados** (pedido: "tem coisas que não estão corretas"): `PROJETO-CARCACA.md` §3 (tabela v0.4), §4 (botões topo/fundo, não mais lado direito) e §5 (M2×4, bossas 55/135/245/305°, BOOT/RESET sob a bateria, sem furos na tampa); `datasheets/LEIA-ME.md`, `AGENTS.md`, `CLAUDE.md`, `docs/00`, `DIMENSOES.md`, `BRIEFING-3D.md` (XIAO → Waveshare, malha 3D → blockout); nota de atualização no topo de `RELATORIO-PESQUISA.md` e `docs/01` (corpo histórico mantido). **Ainda com XIAO no corpo, só como histórico:** `docs/01`, `RELATORIO-PESQUISA`, `auditoria-hardware`, `encaixe-eletronico-3d`, `alternativas-hardware`, `folha-medicao-mockup`. LaTeX não recompilado.
- **`docs/folha-medicao-mockup.md` reescrita** para a v0.4 (Waveshare, Ø60×22, `T` e anel, gabaritos, escora de 34,5 mm); RF remetido a `roteiro-teste-placa-rf.md`.
- **Folgas corrigidas (busca de layout em grade):** Mute → (−3,0; −24,0) e mic → (4,0; −25,0) em `layout_v01.py` (v0.4), `blockout_v04.py` e docs; folga à parede 1,17 e 1,39 mm (antes 0,83 e 0,57); blockout aprovado de novo, gabaritos regerados. **Sem solução:** speaker (0,74) e PTT (0,75) no topo: a busca não achou posição com ≥ 1,0 mm de parede, ≥ 0,5 mm entre peças e à bateria. Pôr os três botões/mic embaixo atinge 1 mm, mas a parede de baixo fica contra a base do dock aberto (afeta também o Mute e o mic atuais).
- **Layout v0.5 (decisão: o melhor para o projeto e para o uso):** botões e mic saem da parede de baixo (que encosta na base do dock aberto) e do topo lotado. PTT a 55° e Mute a −63° (paredes laterais altas), mic a −120°, speaker no centro do topo (0; 23,75). Escolha por busca em grade (polígonos girados, parede ≥ 1,0 mm, ≥ 0,5 mm entre peças/bateria/placa/aba USB). `blockout_v04.py` ganhou caixas giradas; rerodado: APROVADO e critério de 1 mm **atendido** (speaker 1,73; PTT/Mute 1,18; mic 1,17). `layout_v01.py` (v0.4) ganhou `rectp()` (retângulo girado, teste de sobreposição SAT) e usa as mesmas posições: dá os mesmos números do Blender (speaker 1,73; PTT/Mute 1,18; mic 1,17), uma conferência independente. Gabaritos regerados. Risco novo: PTT a ~35° da antena suposta (R5 no roteiro de RF). Mic a −120° fica perto do cabo USB (ruído, a testar).
- **D7 em `hardware/DECISOES.md`:** ferramenta do modelo final/STEP. Rust considerado e descartado; adiar o STEP até `T` ser conhecido; CadQuery/build123d quando chegar a hora (instalação depende de autorização). Verificado que não há ferramenta de STEP instalada. Nada instalado.
- **Configuração padrão** (pedido: seguir com um padrão e trocar depois): `PARAMETROS-CARCACA.md` §6 (T = 7,5, anel 0, M2×4, antena à direita, USB 13,8×4,5). A instalação do CadQuery em venv isolado para gerar STEP foi **negada** pelo classificador do modo automático; nada foi instalado e o STEP não foi gerado.
- **STEP gerado** (`modelo3d/cad_v05.py`, CadQuery 2.8.0 em venv temporária, instalação autorizada pelo usuário): `deskmind_puck.step` (14 sólidos), `deskmind_dock.step` (2), `relatorio-cad.json`. Pesquisa de placa substituta (Waveshare Touch 1.28, Makerfabs, M5Dial 32,3 mm de altura): nenhuma tem espessura documentada que caiba; nada trocado. **Defeito achado pelo CAD:** bossas a 55°/245°/305° colidiam com PTT, mic e Mute; movidas para 40°/130°/195°/335° em `blockout_v04.py`, `cad_v05.py`, gabaritos e docs; Blender rerodado: aprovado. Dois erros meus no caminho: rotação em torno da origem do mundo no script CAD (corrigida) e uma candidata de bossa que cairia na abertura do USB-C (excluída). D7 reescrita.
- **Compra em reais:** anúncio do AliExpress Brasil enviado pelo usuário (item 1005006505323273) analisado: título, imagens (fotos Waveshare, sem dimensões) e preço indicado nos parâmetros do link (R$ 102,13 promoção / 115,68 cheio, não confirmado na página). Registrado em `alternativas-hardware.md` (P-08). Não verificado: variante sem touch, frete, espessura.
- **Esquema V1.1 da Waveshare (GitHub oficial) lido por imagem: corrige o que eu tinha lido do PDF do wiki.** V1.1: **R3 = 360 kΩ = 500 mA** (antes 160 kΩ = 1 A), divisor da bateria **200k/100k** (antes 100k/100k), J2 pino 1 = VBAT. O PDF do wiki era de revisão anterior. Atualizados `ESQUEMA.md`, `DECISOES.md` D4, `alternativas-hardware.md`, `roteiro-teste-placa-rf.md`, `06-produto.tex` (LaTeX **não recompilado**) e `datasheets/LEIA-ME.md`; PDF arquivado em `hardware/datasheets/placas/`. D4 deixa de exigir troca do R3 se a placa for V1.1; ler o R3 na placa que chegar. Repositório da Waveshare: sem STEP nem espessura. Revisão da placa vendida no AliExpress: **não sabida**.
- **`T` estimada** (pedido: um valor próximo do real para prosseguir): `PARAMETROS-CARCACA.md` §6.1, faixa 5–7 mm, proxy 6,5, **estimativa sem fonte direta**; o padrão de projeto continua 7,5 (teto) e a carcaça não mudou. Premissa: pinos 2×20 não soldados.
- **Detalhamento do dock e da tampa (CAD):** novo `modelo3d/cad_dock_v05.py` (CadQuery): base com canal, 2 orelhas, 2 tocos de pino Ø2, puck simplificado com abas redondas e aba da escora, escora com fenda; poses aberta/fechada com interferência verificada (zero). **Correção importante:** com a dobradiça real o eixo precisa ficar 3,6 mm acima da face traseira (a 1ª versão, a 2,25 mm, batia 15 mm³ na base), e a escora passa a **31,0 mm** (pé fechado a 51,0; topo aberto ≈ 74 mm), substituindo 33 e 34,5 mm. `gabaritos.py`, `PROJETO-CARCACA.md` §6, `folha-medicao-mockup.md` atualizados; `cad_v05.py` perde o dock antigo e ganha **entalhes de alavanca** (90°/270°). O dock do Blender (`dock_v04.py`) e `dock_cinematica.py` ficam como histórico (sem dobradiça). Não modelado: pinos da escora, detente, tolerâncias de impressão além de 0,2 mm; nada impresso.
- **Dock em formato de impressão 3D (pedido do usuário):** `cad_dock_v05.py` refeito com a carcaça real do puck (via `cad_v05.py`) e com projeto para impressão: escora de 10 mm com garfo, pontas redondas e furo Ø2,2 + pino Ø2 (antes sem furo), canal de 12 mm, rebaixo de 1,3 mm que trava o pé aberto, orelhas da base descendo até a mesa (sem overhang), abas da dobradiça e da escora no puck. Escora passa a **31,9 mm** (pé fechado 51,9). Verificado: interferência zero (aberto e fechado), STL fechados (0 arestas abertas, volumes batem). Saída: `modelo3d/impressao/dock_base.stl`, `dock_escora.stl`, `LEIA-ME.md` (hastes de 2 mm a comprar, sugestões não testadas). **Não feito:** STL do puck para impressão, fatiamento, teste de impressão; montagem no Blender (`montagem_v05.py`) ainda não escrita. Pedido do usuário para ler dimensões no anúncio do AliExpress: a página é carregada por script e não entrega especificações a download simples; uma segunda tentativa trocando o identificador do navegador foi negada pelo modo automático e não repeti.
- **STL do puck para impressão e montagem no Blender:** `cad_dock_v05.py` exporta `impressao/puck_corpo.stl` (60 × 63,6 × 22; 11,3 cm³) e `puck_tampa.stl` (4,3 cm³), malhas fechadas (0 arestas abertas); corpo com frente na mesa, tampa com a aba para cima. Novo `modelo3d/montagem_v05.py` (Blender, importa os STL do CAD): `deskmind_montagem.blend` e 5 renders (`render-montagem-*.png`) do dock aberto e fechado. Renders conferidos a olho (puck a 67,5° na escora; fechado deitado). Corrigidos 2 defeitos de apresentação (poses sobrepostas e envelopes sólidos). `dock_v04.py` e `deskmind_dock.blend` ficam obsoletos. **Atenção:** os STL do puck valem para T = 7,5 (suposto); abas da dobradiça precisam de suporte.
- **Variante T = 9,5 mm (anel 2 mm):** gerada com `cad_dock_v05.py 67.5 20 35 9.5 2` em `modelo3d/impressao_T9.5/` (dock_base, dock_escora, puck_corpo 24 mm de altura, puck_tampa, puck_anel 0,8 cm³ + relatório). CAD sem interferência aberto/fechado (topo aberto 74,8 mm). O dock não muda. Os arquivos de T = 7,5 em `impressao/` foram restaurados intactos. Usuário informou que a mesa da impressora é grande: tamanho não limita. Não fatiado nem impresso.
- **Montagem Blender da variante T = 9,5:** `montagem_v05.py` aceita `-- T9.5` (lê `stl_T9.5/`); gerados `deskmind_montagem-T9.5.blend` e 5 renders `render-montagem-T9.5-*.png` (38 objetos); STEP da variante em `step_T9.5/`. Renders de T = 7,5 conferidos (os 5) e o lado a lado de T = 9,5. `CLAUDE.md` e `AGENTS.md`: linha "sem STEP" corrigida. Nada impresso.
- **Componentes detalhados + fiação + esquema (pedido do usuário: modelar tudo, ligar e montar no Blender):** novo `modelo3d/componentes_v05.py` (placa, tela, USB-C, MX1.25, bateria, amp, speaker, 2 botões, mic com flex, 19 fios, pino atuador impresso); `fiacao-v05.json`, `relatorio-fiacao.json` (zero colisão e zero toque entre redes após corrigir o 1.º traçado: 11 colisões, 9 pares), `stl_comp/` (26 STL), `impressao/botao_pino_x2.stl`. `montagem_v05.py` agora monta componentes e fios nas poses aberta e fechada e num puck interno com 4 vistas (`render-montagem-interno_*.png`; costas, corredor, corte em pilha, corte 3/4). `hardware/esquema/gerar_esquema_v05.py` → `esquema-eletrico-v05.svg` (revisado a olho). Registro `hardware/mecanica/COMPONENTES-3D.md` com cota oficial × estimada por peça. Achados: botões inacessíveis sem pino impresso; bateria cobre todos os pads e o corredor de fios some se a placa tiver 7,5 mm; PCM da bateria e passivos sem lugar; pinout dos headers TBD. LaTeX recompilado a pedido (31 páginas, sem erros). Só T = 7,5; a variante 9,5 segue só com envelopes. Nada soldado, impresso ou testado.
- **Ajuste dos demais (variante T = 9,5):** `componentes_v05.py` generalizado (placa proxy = T − 1, dorso fixo em 13,5; args `T A sufixo`); regressão em T = 7,5 e execução em T = 9,5 com zero colisão e zero toque entre fios; `montagem_v05.py -- T9.5` agora monta componentes, fios e 4 vistas internas (`deskmind_montagem-T9.5.blend`, `render-montagem-T9.5-interno_*.png`). Corrigido o nome dos renders internos (a variante sobrescrevia os de 7,5; refeitos). `COMPONENTES-3D.md` atualizado.
- **Modelo na web (pedido do usuário: "renderize na web"):** `modelo3d/exportar_web.py` exporta `web/modelo.glb` (146 peças, 5 MB); página `web/index.html` (three.js 0.128 via jsDelivr: puck por dentro, dock aberto e fechado, camadas, translucidez, corte por eixo, clique mostra fonte/status da cota; abas Circuito e Achados). O servidor não serve `.glb`, então o modelo vai em `web/modelo-glb-base64.txt`. Testado localmente em Edge sem janela. Publicado como artefato **privado** (só o dono vê): https://claude.ai/artifact/T7XuVHQxeMcFP7aoFpi498. Compartilhar é com o usuário. Servidores locais de teste encerrados.
- **Render realista (pedido do usuário: absorver técnicas da pasta `modelo-3d` para deixar o modelo realista):** novo `hardware/mecanica/modelo3d/render_realista.py` (Blender, Cycles). Adaptado da pasta do usuário só a técnica: biblioteca de materiais Principled com rugosidade por ruído e microrrelevo, estúdio com 3 luzes de área, AgX e denoise. Nada de peça, marcação ou dado do projeto do ROV foi copiado. Acrescenta bordas chanfradas nas peças impressas e uma tela com rosto ilustrativo gerado no script (não é a arte final do avatar). Cores e rugosidades são escolhas visuais, não medidas. Gera `render-real-*.png` (5 vistas, qualidade de teste 1200×750, 48 amostras). Não altera os `.blend` nem a geometria. Pendente: render final, variante T9.5 e a decisão de afinar o puck (opção B) e o dock.
- **Modelo v0.6 (opção B), dock arredondado e render com textura (pedido do usuário):** novos `cad_v06.py`, `cad_dock_v06.py`, `componentes_v06.py`, `montagem_v06.py` em `hardware/mecanica/modelo3d/` (a v0.5 não foi alterada). Amplificador MAX98357A passa para uma placa própria (projeto, ainda não desenhada) na camada da bateria, o que baixa o puck de 22 para 18,5 mm; frente com filete de 2,2 mm. Dock: base 66×64×6 em forma de "D" com cantos grandes, orelhas em barril e escora em quadro vazado; fechado fica com 24,5 mm (antes ~30). Fiação refeita para o amplificador novo. Verificado: interferência zero nas duas poses; fios sem colisão e sem toque (CadQuery). `render_realista.py` ganhou linhas de camada da impressão, relevo em duas escalas, profundidade de campo e vistas laterais; imagens `render-real-v06-*.png` (qualidade de teste). Cotas novas em `DIMENSOES.md` (seção v0.6). Não verificado: impressão, malha fechada dos STL novos, variante T9.5 da v0.6, PCM da bateria, placa do amp. Saídas: `stl_v06/`, `stl_comp_v06/`, `impressao_v06/`, STEP `*_v06.step`, `deskmind_montagem-v06.blend`.
- **v0.6b (pedido do usuário: afinar o puck e dar mais destaque à tela; "faça todas"):** feitas as opções A e B; a C (bateria menor, Ø≈54) NÃO foi feita porque exige refazer a disposição interna com um modelo de bateria ainda não confirmado. A: janela da tela Ø33,4 → Ø35,4 e bisel preto embutido Ø35,4–Ø44 × 0,6 (peça nova `puck_bisel.stl`, a imprimir em preto ou pintar); o vidro do módulo passa a Ø35 (estimado). B: puck de 18,5 → 17,6 mm (frente 1,2; folgas 0,5 → 0,3; tampa mantida em 1,5 por causa do parafuso); filetes 2,0 (frente) e 1,2 (traseira). Conjunto fechado: 23,6 mm. Verificado: interferência zero nas duas poses; fios sem colisão nem toque (CadQuery). Não verificado: impressão, folgas de 0,3 com a placa real, cor do bisel. Arquivos alterados: `cad_v06.py`, `cad_dock_v06.py`, `componentes_v06.py`, `montagem_v06.py`, `render_realista.py`; cotas em `DIMENSOES.md`.
- **Avatar e reações (pedido do usuário):** novo `hardware/modelo/avatar/avatar-preview.html`, protótipo desenhado por código (sem firmware nem imagem copiada) da cabeça do robô na tela redonda 240×240. Tem as 12 expressões da folha (neutro, feliz, ouvindo, pensando, surpreso, triste/bateria fraca, dormindo, confuso, determinado, amor, processando, acenando) e 7 novas propostas (falando, carinho, cutucada, mudo, carregando, sem conexão, lembrete, entediado), sem limite fixo: cada reação é uma linha em `S` e um caso de desenho. Os eventos seguem a máquina de estados oficial de `docs/RELATORIO-PESQUISA.md` §8.1 (marcados "oficial") e os requisitos RF-08, RF-10 e RF-11; o resto está marcado "proposta". Decisão proposta, não aprovada: mostrar só a cabeça (o corpo inteiro da folha fica ilegível em 32,4 mm). Não verificado: arte final, memória e fps no ESP32-S3 (PSRAM da placa Waveshare não confirmada), detecção de toque (RF-08 ainda sem sensor definido). Visto só em Edge sem janela. Publicado como artefato privado.
- **v0.6c e robô de corpo inteiro (pedido do usuário):** (1) a tela estava 1,5 mm mais funda que a face; agora o vidro fica rente à face (rebaixo de 0,1) e a placa frontal só existe fora da tela, com um colar que prende o aro do PCB por cima. Puck 17,6 → 16,2 mm; conjunto fechado 22,2 mm. Corrigi o envelope do USB-C (altura real 3,26, no meio do PCB). Verificado: interferência zero nas duas poses; fios sem colisão. Não verificado: retenção real do PCB, espessura real da placa (H depende dela). Os renders `render-real-v06-medio-*.png` estavam sendo regerados com essa geometria quando a sessão terminou; a galeria publicada ainda mostra a versão anterior. (2) `avatar-preview.html` agora desenha o robô de corpo inteiro (tronco, braços, pernas e pose por reação), com alternância para só a cabeça; legibilidade na tela real de 32,4 mm não verificada.
- **v0.7, dock mais 1:1 com a prancha (pedido do usuário):** análise da prancha: berço em arco que segura o puck (removível), barril de dobradiça comprido na frente, base plana com sola cinza escura, escora em quadro, vidro preto grande com aro, botões laterais em pílula, alça de cordão no topo. Feito em `cad_dock_v06.py`/`cad_v06.py`/`montagem_v06.py`/`render_realista.py`: berço com aro de retenção e barril, canal e escora mais largos, bisel preto Ø48, sola escura na base (shader). Verificado: interferência zero nas duas poses; fios sem colisão; render de teste conferido. NÃO feito: botões em pílula, alça de cordão, mecanismo da escora como na prancha (aqui o pé desliza no canal; a geometria da prancha não fecha como barra fixa), cotas de `DIMENSOES.md` v0.7. Galeria publicada e renders médios ainda são da versão anterior.
- **Componentes mais reais (pedido do usuário), em andamento:** baixei da wiki oficial da Waveshare a foto da face traseira com cotas (`scratchpad/fotos`, não copiada ao projeto). Em `componentes_v06.py` entraram, com posição MEDIDA na foto (escala R 18,25 = 13,34 px/mm, ±0,3 mm; placa girada 90° no puck): módulo ESP32-S3 QFN 7×7, flash SOP8 208 mil, BOOT, RESET, IMU e CIs auxiliares, regulador, MX1.25 (estava no lugar errado) e, opcionais (`DESKMIND_HDR=1`), os dois headers fêmea 2×10 de 1,27 mm (corpo 5,0×12,7 medido; **altura TBD**, 3,4 EST). Tamanhos de tácteis, CIs auxiliares e IMU são estimados. **Achados:** (1) a placa tem headers fêmea soldados no dorso, e a fiação antiga (pads nominais) atravessa os corpos deles; (2) com o MX1.25 na posição real, o fio do microfone e a fita do flex o tocam (0,02 e 0,24 mm³) e os fios da bateria tocam o BOOT (0,4 e 0,8 mm³). **A fiação precisa ser refeita** com o pinout real; `FIACAO` está em PROBLEMAS até lá. Não feito: demais componentes (bateria com PCM, ICS-43434, MAX98357A, alto-falante, B3F) com fotos reais; renders e galeria desta versão; as ferramentas Blender MCP e skills (autorizadas pelo usuário, não instaladas).
- **Fiação refeita em torno do MX1.25 real (continuação):** os fios da bateria agora entram pela face sul do conector real (pinos escalonados em x, EST; pino 1 = VBAT a confirmar) por faixas em y −21,8/−22,8, fora das bossas e a oeste das colunas de pads; o VIN do amp passou para y −21,4; a fita do flex corre para leste ao longo de y ≈ −13 (fora do MX1.25) e os fios do mic sobem para z 10,0–11,8. **Colisões fio × peça: 0.** **Ainda com problemas:** 3 toques fio × fio na zona dos pads (MIC_3V3×AMP_GND −0,32; MIC_SCK×MIC_SD −0,15; MIC_SCK×AMP_DIN 0,03 mm). Pads GPIO continuam nominais e a fileira y −13,5 coincide com o header H1 real; a solução definitiva espera o pinout real (Waveshare). Renders médios do dock em andamento (2 de 5 vistas); montagem e galeria ainda não atualizadas.
- **Componentes um a um (pedido do usuário) — 1 de 7 feito:** pasta nova `hardware/mecanica/componentes_reais/` com `estudio_comp.py` (estúdio Cycles genérico: PBR procedural, metal escovado/estanhado, 3 luzes, vista lateral/frente/3q) e `comp_<nome>.py` por componente. Ordem (simples -> complexo): 1 Omron B3F-1000 (**feito**: `comp_b3f.py`, `render-b3f-lateral-medio.png`), 2 alto-falante SP-1511S-2, 3 microfone ICS-43434 + flex, 4 bateria LiPo 603040, 5 MAX98357A (PCB própria), 6 placa Waveshare (dorso real já posicionado), 7 conjunto final. **B3F:** os PDFs da Omron e do Purdue não abriram (404/bloqueio); só corpo 6±0,2 e altura 4,3±0,2 vêm do desenho (por listagens); base preta, tampa de inox que envolve as laterais, plunger Ø3,5 marfim e os 4 terminais (passo 6,5 x 4,5) são ESTIMADOS e precisam ser conferidos no desenho oficial. Sem ferrugem: peça nova não a tem; o desgaste é só micro-rugosidade. Falta no render: o horizonte do piso ainda aparece.
- **Componente 2 de 7 feito — alto-falante SP-1511S-2:** `componentes_reais/comp_spk.py` + `render-spk-lateral-medio.png` e `render-spk-3q-medio.png` (a lateral é pouco informativa em peça tão chata; `estudio_comp.py` ganhou a vista `3q` com câmera mais próxima). Fonte: listagem DigiKey (15,00 x 11,00, altura 2,85, porta no topo, terminais de mola, ímã Nd-Fe-B); o PDF da LCSC veio bloqueado e não foi contornado. **Estimados:** janela da porta 9,2 x 4,6, tela de proteção, gaxeta, terminais (2 lâminas douradas no lado −X) e raios. O irmão SP-1511-2 lista altura 3,5: conferir no desenho. Próximo: ICS-43434 + flex.
- **Componentes 3, 4 e 5 de 7 feitos (`hardware/mecanica/componentes_reais/`):** (3) **ICS-43434 + flex** (`comp_mic.py`): cotas OFICIAIS do desenho do datasheet (fig. 15, p. 19: corpo 3,50 x 2,65 x 0,98, tampa 0,75, 5 pads 0,600 x 0,522, porta Ø0,375, anéis Ø1,025/1,625); flex (filme, stiffener, 6 traços, contatos ZIF passo 0,5) com espessuras ESTIMADAS; renders `render-mic-chip-3q-medio.png` e `-lateral-`. (4) **LiPo 603040** (`comp_bat.py`): só 6 x 30 x 40 de varejo; selagem, abas, PCM 18 x 4,5 x 0,8 e fios ESTIMADOS (PCM continua TBD); `render-bat-3q-medio.png`, `-lateral-`. (5) **Placa do MAX98357A** (`comp_amp.py`): placa e pads do projeto v0.6; CI TQFN-16 3 x 3 x 0,75 oficial; datasheet não traz o desenho do encapsulamento (passo/pinos ESTIMADOS); `render-amp-3q-medio.png`, `-lateral-`. `estudio_comp.py` ganhou foco (`DESK_FOCUS`, `DESK_SUF`) e materiais de pouch, etiqueta, fio e cerâmica. Faltam: placa Waveshare e conjunto final.
- **Componente 6 de 7 feito — placa Waveshare (`componentes_reais/comp_wav.py`) e ERRO DE QUIRALIDADE CORRIGIDO:** a foto oficial é a vista por TRÁS; na v0.6 eu mapeei as posições do dorso espelhadas (`pic(x,y) = (-y, x)`). O correto é `(-y, -x)`. Consequência: o MX1.25 real fica ao NORTE (puck x −8,4; y +6,1), e BOOT/RESET trocam de lado. `componentes_v06.py` corrigido; os fios da bateria agora sobem pela lateral oeste (POS x −12,4 / y −21,8; NEG x −11,4 / y −22,8, z 10,3 e 11,3) até a face sul do conector, desviando do USB-C. Verificação: colisões fio x peça = 0; permanecem os 3 toques fio x fio na zona dos pads (−0,32 / −0,15 / 0,03 mm). Placa: PCB Ø36,5 com aba USB (R, 12,81, 5,48 oficiais), módulo/vidro da tela, flex, ESP32-S3 7x7, flash SOIC-8, BOOT/RESET, IMU e CIs auxiliares, MX1.25, headers 2x10 (altura EST/TBD) e 34 passivos 0402 de posição ESTIMADA (não são os reais). Renders: `render-wav-dorso-frente-medio.png` e `render-wav-tela-3q-medio.png`. Falta o item 7: reconstruir a montagem do Blender com tudo e renderizar o interior.
- **Comparações real x modelo (pedido do usuário):** `hardware/mecanica/componentes_reais/comparacoes/comparacao-{b3f,alto-falante,microfone,bateria,amplificador,waveshare}.png`, cada uma com foto real à esquerda, render Cycles à direita e a lista de diferenças. Fotos de referência em `componentes_reais/fotos_referencia/` (LCSC C93157 para a B3F; Adafruit para o breakout do ICS-43434 e do MAX98357A; OpenELAB para a LiPo 603040 de 600 mAh; wiki Waveshare para a placa), baixadas só para comparação local. **Sem foto real: alto-falante** (páginas e PDFs bloqueados) e a fita flexível do microfone. Limites: o amplificador e o microfone comparam só o CI (as placas reais são breakouts da Adafruit, diferentes das nossas); a bateria real é de 600 mAh. **Diferenças a corrigir no modelo:** B3F sem os 4 rebites pretos e com terminais retos (real: dobrados em L); bateria sem fita Kapton amarela, sem texto impresso e sem conector; tampa do microfone mais escura que a real; passivos da Waveshare aleatórios. A montagem do Blender foi reconstruída e `render-real-v06-medio-puck_costas_interno.png` regenerado (ainda não conferido nem publicado).
### 2026-12-15 — Claude Code — B3F v2 e avatar em 240 px
- **B3F (`componentes_reais/comp_b3f.py`):** fundo com nervuras, pés, ranhuras e texto OMRON/B3F em relevo (formas lidas na foto ampliada; medidas estimadas); pernas com joelho em V (~0,5 mm); caracteres "Z"/"9" na chapa (leitura incerta, a confirmar com o usuário); cúpula do êmbolo com fillet 1,5. Renders médios em andamento.
- **Avatar (`hardware/modelo/avatar/avatar-preview.html`):** buffers internos passaram de 120 para 240 px (escala 2× no desenho, sem ampliar depois); proporções do corpo medidas na folha de reações (cabeça ~39%, tronco ~35%, pernas ~24% da altura); contornos escuros. Backup: `avatar-preview.bak-20261215.html`. Não verificado em tela física.

### 2026-12-15 — Claude Code — avatar com arte da própria folha
- `hardware/modelo/avatar/sprites/01..12-*.png` (240×240, fundo transparente): 12 poses recortadas de `robo-pixelado.jpeg` (fundo removido por preenchimento a partir da borda). `avatar-preview.html` ganhou o modo "Arte da folha" (padrão): sprite por estado com fade de 0,18 s, respiração leve e efeitos por código (mudo, carregando, sem conexão, alarme, cutucada, barras de fala). Estados sem pose própria reaproveitam a mais próxima (ex.: carinho = feliz, alarme = surpreso). O modo vetor anterior continua em "Vetor (código)". Limitação: olhos não piscam (fazem parte da imagem). Não verificado em tela física.

### 2026-12-15 — Claude Code — avatar interativo (olhar, piscar, clique)
- `avatar-preview.html`, modo "Arte da folha": nos sprites neutro, ouvindo, pensando e acenando, os olhos baked são cobertos por um visor e redesenhados por código (posições medidas nos PNGs). Olhar segue o cursor (olhos ±2,6 px, leve inclinação da cabeça), pisca a cada 2,2–5,2 s, clique na metade de cima do robô = carinho, na de baixo = cutucada. Demais poses mantêm os olhos da arte. Verificado só no navegador (sem mover o mouse em headless); não testado em tela física.

### 2026-12-15 — Claude Code — B3F v3 e alto-falante v2
- **B3F (`componentes_reais/comp_b3f.py`):** conforme pedido do usuário e foto DigiKey (`fotos_referencia/b3f_digikey.jpg`): sem "Z"/"9" na chapa; pernas retas rentes ao corpo com dobra curta para dentro na ponta (ponta em z −3,1, EST); êmbolo cilíndrico de topo plano (fillet 0,3). Corpo mantém 6×6×4,3 oficial. Renders `render-b3f-{3q,fundo-3q,lateral}-medio.png`; `comparacoes/comparacao-b3f.png` refeita.
- **Alto-falante (`comp_spk.py`, v1 em `comp_spk_v1_20261215.py`):** refeito com o datasheet oficial Soberton (`fotos_referencia/spk_soberton_datasheet.pdf`, p.5) e 4 fotos do fabricante (`spk_s2_*.jpg`): 15±0,15 × 11±0,15; altura 3,8±0,2 (molas livres) / 2,7±0,2 (em uso) — a listagem DigiKey (2,85) estava errada. Corpo 2,5 + pad 0,3. Lido nas fotos (EST): janela 11,8×8,7, aba 2,6×1,3, placa traseira, fendas, molas. Materiais novos no estúdio: pad_prata, peek_membrana, niquel_ouro, mola_prata. Renders em andamento.

### 2026-12-15 — Claude Code — B3F v4 (pernas arqueadas, êmbolo largo) e comparações
- B3F: pernas arqueadas restauradas (a versão reta foi erro de interpretação de "mais reto"); êmbolo Ø4,1 com topo em 4,1 mm (limite inferior da tolerância oficial 4,3±0,2), furo da chapa Ø4,6. Alto-falante: renders de frente, costas e lateral. `comparacoes/comparacao-b3f.png` e `comparacoes/comparacao-alto-falante.png` refeitas. Um render em lote foi encerrado pelo sistema por falta de memória; refeitos um por vez.

### 2026-12-15 — Claude Code — resposta da Waveshare, desenho 2D e STEP oficiais
- **E-mail da Waveshare (colado pelo usuário):** V1.1 carrega a 500 mA; o terminal "+" do conector da bateria vai ao positivo da bateria; desenhos 2D/3D na wiki. A numeração do pino do MX1.25 continua sem resposta.
- **Baixado para `hardware/datasheets/placas/waveshare_wiki_20261215/`:** `ESP32-S3-LCD-1.28.zip` (DWG, PDF e STEP; extraído em `zip_hw/`), `desenho2d_oficial.pdf`, `sch_wiki_v10_R3-160k_1A.pdf` (**atenção: o esquema da wiki é a V1.0, R3 160 kΩ = 1 A; o V1.1 correto continua em `hardware/datasheets/placas/waveshare-esp32-s3-lcd-1.28-esquema-v1.1.pdf`**).
- **Medido no STEP:** placa até o topo dos headers 2×10 = 7,9 mm (4,5 mm de header); sem eles, 6,7 mm; PCB 1,6 mm; Ø36,5; 39,5 mm com a aba USB-C. Registrado em `DIMENSOES.md`. **Impacto:** o puck v0.6 usa o proxy 7,5 mm; com headers excede 0,4 mm. Decisão pendente: retirar os headers (6,7 mm) ou subir T para 7,9. CAD não alterado.
- Atualizados `AGENTS.md`, `CLAUDE.md`, `hardware/DECISOES.md` (carga 500 mA resolvida; espessura medida). Não verificado: se a placa vendida traz os headers soldados.

### 2026-12-15 — Claude Code — placa Waveshare refeita do STEP oficial + foto como textura
- `componentes_reais/comp_wav2.py`: geometria 100% do STEP oficial (207 sólidos agrupados em lcd, pcb, headers, usb, botoes, mx125, ic, passivos). `tex_wav.py` gera `texturas/pcb_dorso.png` (foto sem os componentes) e `comp_dorso.png` a partir de `fotos_referencia/waveshare_dorso_cotas.png`, calibrada (px = 476+13,55x; py = 404+13,55y) e verificada por sobreposição com os contornos do STEP. `estudio_comp.py`: materiais `pcb_foto`, `comp_foto`, `conn_foto` (foto só nas faces de topo). A PCB real é AZUL (a versão anterior era preta). Renders `render-wav2-{dorso,tela}-3q-medio.png` e `comparacoes/comparacao-waveshare.png`. Não verificado: espessura da máscara, relevo da serigrafia, cores individuais dos componentes.
- A placa antiga (`comp_wav.py`) e o puck v0.6 não foram alterados; o puck ainda usa a placa de 7,5 mm de proxy.

### 2026-12-15 — Claude Code — decisão dos headers (T=6,7) e variante do puck
- Decisão delegada pelo usuário ("vc decide"): placa Waveshare **sem os headers** (6,7 mm pelo STEP oficial; com eles 7,9 mm). Premissa: os headers de 2×10 são opcionais para este produto (não verificado se o kit vem com eles soldados). Alternativa descartada: T=7,9 (puck 0,4 mm mais grosso que o proxy atual).
- Gerada a variante `hardware/mecanica/modelo3d/variante_T6.7/` (cópia de `cad_v06.py` + `componentes_v06.py`, rodada com T=6,7; os arquivos v0.6 originais NÃO foram tocados): `RESULTADO OK`, sem interseções, H = 15,4 mm (o v0.6 com T=7,5 tem 16,2), 0 colisões fio×peça; persistem os toques fio×fio já conhecidos (MIC_3V3×AMP_GND −0,32 mm, MIC_SCK×MIC_SD −0,15, MIC_SCK×AMP_DIN 0,03), pois dependem do pinout real do MX1.25 e do esquema.
- Pendente: a placa nessa variante ainda é a modelada à mão (proxy); a geometria do STEP (`componentes_reais/stl_wav2`) ainda não foi encaixada na montagem Blender, nem renderizada a montagem T6,7.

### 2026-12-15 — Claude Code — placa do STEP encaixada no puck T=6,7 (estúdio)
- `componentes_reais/puck67.json` + `stl_puck67/`: pilha interna da variante T=6,7 (bateria, amp, alto-falante, botões, microfone de `variante_T6.7/stl_comp_v06`) com a placa Waveshare do STEP oficial (sem headers), girada −90° em Z e deslocada para a frente em z=15,3 (mapa STEP→puck: x_puck = y_step, y_puck = −x_step, igual ao `pic()` do CAD). `estudio_comp.py` ganhou `"pose"` por peça no JSON. Renders de teste/medio `render-puck67-{frente,costas}-3q-*.png`: USB-C do lado −X como no CAD, sem interpenetração visível (conferência visual, não por interseção booleana).
- Não feito: carcaça/dock T=6,7 (a montagem `montagem_v06.py` depende de `cad_dock_v06.py` com T=6,7 e do `stl_v06`), fiação sobre a placa nova, textura por classe das peças não-placa.

### 2026-12-15 — Claude Code — bateria 603040 v2 a partir da foto (mesmo nível da Waveshare)
- `componentes_reais/comp_bat.py` v2 (backup `comp_bat_v1_20261215.py`): corpo prateado + fita âmbar do PCM + fios + conector 2 vias, com a FOTO do vendedor (ZECA 603040 3,7 V 600 mAh 2,22 Wh, CE, lixeira) como textura (`texturas/bat_dorso.png`, `mapa_bat.json`; `estudio_comp.py`: `mat_foto` com mapa configurável, materiais `bat_foto`/`bat_kapton`). Render `render-bat-3q-medio.png`.
- ACHADO (estimativa por foto, escala assumindo corpo prateado = 40 mm): com o PCM enrolado em fita o conjunto tem ~51,9 mm de comprimento x 30,6 de largura (diagonal ~60 mm), contra o envelope 31 x 41 do CAD v0.6 e o Ø interno ~56 mm do puck. RISCO DE NÃO CABER se a célula comprada tiver o PCM no fim da bolsa; a foto é de um vendedor (600 mAh, não 800). Pendente: medir a célula real ou escolher célula com PCM dobrado sobre o corpo. Conector e passo não identificados.

### 2026-12-15 — Claude Code — texturização por foto: avaliação do alto-falante, microfone e amplificador
- Alto-falante SP-1511S-2: NÃO texturizado por foto. As fotos oficiais da Soberton (`spk_s2_5-1/7/9.jpg`) são vistas oblíquas em perspectiva; mapear como textura plana de cima distorceria. O modelo v2 já traz os detalhes legíveis nelas (anel de adesivo com aba, janela da membrana, placa traseira de cantos cortados, lâminas de mola e pontas douradas). Sem alterações.
- Microfone ICS-43434 e MAX98357A: só há fotos de breakouts da Adafruit (não são a peça do produto: flex do microfone e PCB próprio do amplificador). Sem alterações; precisam de foto/medida do usuário ou do fabricante.
- Sem alterações de arquivo nesta etapa além deste registro.

### 2026-12-15 — Claude Code — microfone ICS-43434: flex com a cota OFICIAL (AN-000088)
- Fonte achada na web (cópia pública no Chipsmall e no RS; Farnell fora do ar e TDK 503, não contornados): TDK/InvenSense AN-000088 rev 1.0 (`fotos_referencia/ics43434_flex_chipsmall.pdf`, figuras em `an88_fig2/3.png`, fotos oficiais top/bottom). Cotas OFICIAIS da fig. 3: flex 25,00 mm (x −2,29..22,71, origem na porta do mic); cabeça 4,40 de largura até x=6,20; pescoço 3,50±0,07; R0,40 (2); chanfros 45°×0,30 (2) na ponta; stiffener 6,0 na cauda; espessura na borda dos contatos 0,30; ZIF 6 vias 0,5 mm (Molex 0527450697). Pinos: 1 LR, 2 WS, 3 SD, 4 SCK, 5 VDD, 6 GND.
- `comp_mic.py` v2 (backup `comp_mic_v1_20261215.py`): flex refeita com esse contorno (polígono; a primeira tentativa com filetes gerou sólido inválido e foi descartada). Render `render-mic-3q-medio.png`. EST: filme 0,10, stiffener 0,20, traços e dedos de contato.
- Pendente: a cabeça da flex no CAD do puck (`Mic_flex_cabeca`, placa 6,2 × 3,5) ainda não usa 4,40 × 8,49 oficiais; MAX98357A: pacote TQFN 3×3×0,75 já registrado, desenho do pacote ainda não lido do datasheet.

### 2026-12-15 — Claude Code — cabeça da flex do mic oficial na variante T=6,7; MAX98357A
- `modelo3d/variante_T6.7/componentes_v06.py`: `mic_plate` passou de 6,2 × 3,5 para a cabeça oficial 8,49 × 4,40 (AN-000088). Rebuild: `RESULTADO OK`, sem interseções, 0 colisões fio×peça (os 3 toques fio×fio de antes seguem iguais). O sinal de x da cabeça (lado do pescoço) NÃO foi conferido contra a direção real da cauda; os v0.6 originais continuam intactos.
- MAX98357A: o datasheet do projeto (38 p.) só diz TQFN 16 3 × 3 × 0,75 e manda ao site do fabricante para o desenho do pacote e o land pattern; não há cota de passo/almofada nele, então nada foi modelado além do envelope já registrado. Pendente: desenho do pacote (site do fabricante) ou o layout da placa própria.

### 2026-12-15 — Claude Code — variante T=6,7 completa: dock, montagem e cabeça da flex orientada
- `modelo3d/variante_T6.7/`: corrigida a orientação da cabeça da flex do mic (eixo longo ao longo de z, para o lado da cauda: z −2,29..6,20, largura 4,40; o `head_top` do fio passou a BOT_Z+6,2 e `FLEX_L` a 16,51 após a cabeça). Verificado por interseção booleana: cabeça × casca × demais peças = 0 mm³. Puck e dock T=6,7 (`cad_dock_v06.py 67.5 20 35 6.7 0`): `RESULTADO OK`, H=15,4, dock sem colisões em ambas as poses. Fio×fio: 3 toques residuais (MIC_3V3×AMP_GND −0,24; MIC_SCK×AMP_DIN −0,38; MIC_SD×AMP_SD 0,05), a resolver com o pinout real.
- `montagem_v06.py` (cópia com SUF "-T6.7") rodou no Blender: `MONTAGEM OK objetos: 96`, 9 renders `render-montagem-T6.7-*.png` (Workbench; vistos: corte 3q e lateral fechado). A montagem ainda usa a placa MODELADA À MÃO (proxy); a placa do STEP só aparece no estúdio (`puck67.json`). Os arquivos v0.6 originais não foram tocados.

### 2026-12-15 — Claude Code — placa do STEP oficial dentro da montagem T=6,7
- `modelo3d/variante_T6.7/componentes_v06.py`: as peças `Placa_*` feitas à mão foram substituídas pelas do STEP OFICIAL Waveshare (sem headers; grupos Tela_modulo, PCB_STEP, USB-C, botoes, MX1.25, CI, passivos; x_puck = y_step, y_puck = −x_step, frente em z=15,3). `montagem_v06.py` (variante): cores novas para CI/passivos/botões e PCB azul. Rebuild `RESULTADO OK` (sem interseções de casca); montagem Blender re-rodada (`render-montagem-T6.7-*.png`; visto: interno_costas, USB-C e MX1.25 nas posições do desenho oficial).
- NOVAS colisões fio×peça, porque a fiação foi roteada para a placa-proxy: BAT_NEG seg3 × Placa_CI 1,446 mm³; BAT_NEG × passivos 0,153 e 0,016 mm³; PTT_GND × botões 0,080 mm³. Fio×fio inalterado (3 toques). Pendente: rotear a fiação de novo sobre a placa real (depende do pinout MX1.25 e dos pontos de solda reais do esquema V1.1). Pads GPIO continuam nominais.

### 2026-12-15 — Claude Code — pinagem dos headers/J2 lida do esquema V1.1 (fiação não refeita)
- Lido do esquema V1.1 (imagem, 260 dpi): J2 pino 1 = VBAT, pino 2 = GND; tabelas completas de H1/H2 anexadas a `hardware/esquema/ESQUEMA.md`. NÃO verifiquei qual extremidade física é o pino 1 de H1/H2 (sem marca no STEP nem no desenho 2D), então a fiação da variante T=6,7 NÃO foi reroteada (as colisões BAT_NEG×CI, ×passivos e PTT_GND×botão seguem em aberto). Para rotear é preciso o pino 1 físico (foto com marcação ou o silk da placa real).

### 2026-12-15 — Claude Code — colisões fio×peça da variante T=6,7 resolvidas (sem depender do pino 1)
- Decisão do usuário: "escolha o melhor caminho". Escolhido NÃO assumir a posição do pino 1 de H1/H2: o roteamento dos sinais (pads nominais) segue como suposição declarada, e só foram corrigidos os fios que independem dela. `variante_T6.7/componentes_v06.py`: BAT_NEG desceu para o nível ZM−0,9 (sob os componentes reais, acima da bateria; nível próprio para não cruzar BAT_POS) e os fios dos botões para ZW−0,2. Resultado: colisões fio×peça = 0 (eram 4); fio×fio = 3 toques (MIC_3V3×AMP_GND −0,24; MIC_SCK×AMP_DIN −0,38; MIC_SD×AMP_SD 0,05), os mesmos de antes. Montagem Blender re-rodada (`render-montagem-T6.7-*.png`).
- Como o ESP32-S3 permite atribuir I2S/GPIO a quase qualquer pino livre, a atribuição final de sinais a furos dos headers pode seguir a posição física dos fios depois que o pino 1 for conhecido (evitando 0, 3, 45, 46). Pendente: pino 1 físico de H1/H2; refazer o nível dos 3 toques fio×fio.

### 2026-12-15 — Claude Code — verificação do circuito e renders finais (interrompidos por falta de memória)
- Dois processos em segundo plano foram encerrados pelo sistema por memória baixa (NÃO reiniciados por conta própria): (1) renders `final` do estúdio — só saíram `render-wav2-dorso-3q-final.png` e `render-wav2-tela-3q-final.png`; faltam bateria, microfone e `puck67` (frente); (2) a verificação geral de interferência peça×peça da variante T=6,7 (bloco "VERIFICAÇÃO GERAL" ao final de `variante_T6.7/componentes_v06.py`, lento por causa dos 188 passivos): SEM resultado. Já verificado antes por booleana: casca×peças e cabeça da flex = 0; fio×peça = 0.
- Checagem elétrica estática (fiação do CAD × esquema V1.1/ESQUEMA.md): 13 redes consistentes (VBAT, GND, 3V3, I2S_BCLK=GPIO4, I2S_WS=GPIO5, MIC_SD=GPIO13, AMP_DIN=GPIO14, SD_MODE=GPIO17, PTT=GPIO15, MUTE=GPIO16, SPK±); todos os GPIOs existem em H1/H2. Achados: (a) LR do mic precisa de jumper ao GND (pino 1 ao 6, 2,5 mm) — NÃO modelado (5 fios para 6 contatos); (b) carga de 500 mA ≈ 0,63 C na célula de 800 mAh (≈ 0,83 C se for a de 600 mAh da foto): pode exceder o limite da célula, sem datasheet; (c) bateria com PCM em fita (~52 mm) provavelmente NÃO cabe; (d) pads dos sinais ainda nominais (pino 1 físico de H1/H2 desconhecido); (e) 3 toques fio×fio. Funcionamento físico não verificável sem hardware.
- Docs atualizados: `AGENTS.md` (§5b), `docs/01 - Handoff 3D e Baterias.md`, `DIMENSOES.md`.

### 2026-12-15 — Claude Code — verificação de interferência sólido a sólido (T=6,7): erro de projeto achado e corrigido
- `variante_T6.7/componentes_v06.py` (bloco "VERIFICAÇÃO GERAL", 247 sólidos, bbox + booleana; peças do STEP entre si ignoradas): ACHADO REAL — o módulo LCD do STEP oficial (Ø35,6 + ABA de vidro/FPC de ±7,7 mm que sai 3,2 mm além do círculo do lado do USB-C, no nível do vidro) interferia com a placa frontal (49,3 mm³) e o bisel (19,3 mm³). Janela da tela alargada de Ø35,4 para Ø36,2 (`JAN_R`) e rebaixo para a aba no corpo e no bisel (x_puck −21,4..−15,5; y_puck ±7,9; do vidro à face). Resultado: 0,908 mm³ (corpo) e 0,169 mm³ (bisel) residuais (lasca de interseção; não localizada). Demais pares: sem interferência; fio×peça = 0; fio×fio = 3 toques.
- Consequência de design: a aba do vidro fica à vista na frente (notch no bisel do lado do USB-C). Alternativas (não adotadas): aumentar T em ~1,1 mm para afundar o módulo atrás da placa frontal, ou aba coberta com pele de 0,2 mm (não imprimível).

### 2026-12-15 — Claude Code — renders finais concluídos
- Em `hardware/mecanica/componentes_reais/` (2400×1600, 320 amostras): `render-wav2-dorso-3q-final.png`, `render-wav2-tela-3q-final.png`, `render-bat-3q-final.png`, `render-mic-3q-final.png`, `render-puck67-frente-3q-final.png` (visto só o do puck: placa com a aba de vidro do lado do USB-C, bateria, botões e flex; os outros quatro não foram abertos). Rodaram um processo Blender por vez, sem queda por memória. Esses renders são do estúdio (pilha interna), não da carcaça com o rebaixo da aba.

### 2026-12-15 — Claude Code — fiação refeita nos furos reais dos headers (suposições declaradas)
- Decisão ("faça as melhores escolhas e me informe"): wiki da Waveshare lida pelo agente web-fetch — NÃO informa o pino 1 de H1/H2 (só "1.27mm pitch header"). Assumidos, sem fonte: pino 1 na ponta do USB-C; ímpares na coluna externa. `variante_T6.7/componentes_v06.py`: `furo()` dos headers com a pinagem do esquema V1.1; flex do mic na ordem real dos contatos; jumper LR→GND; pistas/níveis do amp reordenados (botões 8,8 / amp 9,5 / mic ≥10,0). Fio×peça 0; fio×fio de 8 para 1 (0,05 mm MIC_SD×jumper). Peça×peça: só a lasca de 0,9 mm³ da aba do LCD.
- `hardware/esquema/LIGACOES.md` (novo) com todas as ligações, componentes faltantes e estado; VSYS para o amp NÃO implementado (falta datasheet do ETA6096). Passivos (33 Ω ×2, 100 kΩ, desacoplamento) só na lista, não no CAD.

### 2026-12-15 — Claude Code — análise do VSYS e do ETA6096
- Datasheet do ETA6096: NÃO obtido (LCSC devolve página de verificação; o agente web-fetch também recebeu vazio; não contornado). Do esquema V1.1 (bloco POWER): VSYS = VBAT via PMOS Q2 + diodo de corpo (D6 não montado), ou seja ≈ bateria. Decisão provisória: VIN do amp por VSYS (H2-3) em vez de soldar no cabo da célula; análise em `hardware/esquema/LIGACOES.md` §6. Não implementado no CAD. Pedido ao usuário: baixar o PDF do ETA6096 no navegador para `hardware/datasheets/carregadores/eta6096.pdf`.

### 2026-12-15 — Claude Code — VSYS no CAD testado e revertido
- AMP_VIN por VSYS (H2-3) implementado e testado na variante T=6,7: 3 colisões fio×fio novas (MIC_WS −0,20; MIC_LR_JUMPER −0,25; BAT_POS −0,30) porque o furo H2-3 coincide com a linha de contatos da flex do mic. Revertido à derivação na aba da bateria; estado final do CAD: fio×peça 0, fio×fio 1 (0,05 mm), peça×peça só a lasca de 0,9 mm³ da aba do LCD. Detalhe em `hardware/esquema/LIGACOES.md` §7. Montagem Blender re-rodada.

### 2026-12-15 — Claude Code — VSYS pelo H1-18 testado e descartado
- AMP_VIN por VSYS (H1-18) testado em T=6,7: fio×peça 0, mas toques com PTT_GND/MUTE_GND (−0,5 no nível 8,7; −0,6 no 10,1). Revertido à derivação na bateria. Backup `componentes_v06.bak_antes_vsys_h1.py`; tentativa `componentes_v06.vsys_h1_18_tentativa.py`. Detalhe em `LIGACOES.md` §8.

### 2026-12-15 — Claude Code — passivos da placa do amp no CAD
- `variante_T6.7/componentes_v06.py`: `Amp_passivos` de 3 para 6 peças 0603 (10 µF, 100 nF, 2×33 Ω, 100 kΩ; valores SUPOSTOS); passivo da direita recuado (invadia 0,25 mm a borda). Verificação: fio×peça 0, fio×fio 1 (0,05 mm), peça×peça só a lasca da aba do LCD (250 sólidos). Backup `componentes_v06.bak_antes_passivos.py`. `LIGACOES.md` §9.

### 2026-12-15 — Claude Code — montagem Blender T=6,7 re-rodada com os 6 passivos
- `montagem_v06.py` (variante_T6.7): `MONTAGEM OK objetos: 90` (a rodada anterior de T=6,7 tinha 96; a diferença NÃO foi investigada), 9 renders `render-montagem-T6.7-*.png` e `deskmind_montagem-T6.7.blend`. Só `interno_costas` foi visto (coerente).

### 2026-12-15 — Claude Code — contagem de objetos da montagem T=6,7 (90 × 96)
- Conferido no `deskmind_montagem-T6.7.blend`: o interno do puck tem 50 objetos = 29 STL (todos presentes, incl. `Amp_passivos` e `Placa_*` do STEP) + 20 fios do `fiacao-v06.json` + 1 cauda da flex; aberto 64, fechado 65. A contagem atual é coerente com as entradas. A causa exata dos 96 da rodada anterior NÃO foi determinada (a configuração de fios/peças daquele momento não foi guardada).

### 2026-12-15 — Claude Code — decisão provisória sobre a aba do LCD; renders conferidos
- `hardware/DECISOES.md`: manter o entalhe da aba do vidro (não subir H em ~1,1 mm); alternativa e condição para reabrir registradas. Renders `perspectiva_fechado` e `interno_corte_3q` (T=6,7) vistos: coerentes (o corte está pequeno no quadro, só enquadramento).

### 2026-12-15 — Claude Code — datasheet do ETA6096 obtido e lido
- Playwright instalado só num venv da pasta temporária (a pedido do usuário) e testado com o Chrome local: o LCSC respondeu "Access Denied"; não contornado. O usuário baixou o PDF em Downloads; copiado (lido antes) para `hardware/datasheets/carregadores/eta6096.pdf` e indexado em `LEIA-ME.md`.
- `LIGACOES.md` §10: sem power-path no ETA6096; CV 4,21 V, terminação 130 mA, pré-carga 200 mA, ISET 82 k = 2 A / 150 k = 1,2 A; R3 = 360 k ≈ 0,45–0,5 A (estimativa coerente com os 500 mA da Waveshare); VSYS não traz vantagem elétrica sobre a bateria (só mecânica); carga de sistema ≥ 130 mA durante a carga impede a terminação (análise, não está no datasheet).

### 2026-12-15 — Claude Code — ETA6096 pág. 4 lida
- A pág. 4 do datasheet só tem gráficos típicos (Vin 5 V, Iset 2 A; célula de 5600 mAh); não há curva do ISET. Anotado em `LIGACOES.md` §10. Fórmula do ISET segue sem fonte.

### 2026-12-15 — Claude Code — lista de compras e render do corte reenquadrado
- `hardware/COMPRAS.md` (novo): 12 itens com estado FIRME/CONFERIR/ADIAR, sem preços; pedido do usuário ("quais são as peças").
- `variante_T6.7/montagem_v06.py`: câmera do `interno_corte_3q` aproximada (de ~208 para ~120 mm); render refeito e visto (conjunto ocupa o quadro).

### 2026-12-15 — Claude Code — passivos conferidos nos datasheets
- MAX98357A e ICS-43434 lidos: bypass 0,1 µF + 10 µF (amp), 2 kΩ em série com SD_MODE se VDD < VDDIO (achado novo), pull-down 100 kΩ e 0,1 µF X7R no mic. 33 Ω sem fonte. `Amp_passivos` com 7 peças (251 sólidos, sem colisões novas). `COMPRAS.md` item 8 e `LIGACOES.md` §11 atualizados. Backup `componentes_v06.bak_antes_2k.py`. Montagem Blender NÃO re-rodada.

### 2026-12-15 — Claude Code — montagem Blender T=6,7 re-rodada (7 passivos)
- 9 renders `render-montagem-T6.7-*.png` e `deskmind_montagem-T6.7.blend` regravados. Visto: `interno_corredor` (fiação sobre a placa do STEP, conector MX1.25 da bateria com o par vermelho/preto; essa vista esconde o amp, então os passivos não aparecem nela). Os outros 8 renders não foram abertos.

### 2026-12-15 — Claude Code — firmware Rust (rascunho) e sprites v2
- Pedido explícito do usuário (2 mensagens): sprites a partir de `robo-pixelado.jpeg` e firmware Rust com avatar, transições e Skills.
- `hardware/modelo/avatar/crop_sprites.py` (recortes 4×2, 128×128 1 bit, 240×240 RGB565 `.bmp/.raw`; saída em `sprites/robo/`, sem tocar nos PNG antigos de `sprites/`) e `prepare_sprites_v2.py` (poses + idle derivado + piscada + squash/stretch, 4 bpp com paleta; saída `src/firmware/assets/*.bin`, 36 arquivos, 1 014 KiB; conferência em `sprites/robo_v2/folha-v2.png`).
- `src/firmware/`: `Cargo.toml`, `rust-toolchain.toml`, `.cargo/config.toml`, `src/{main,protocol,avatar,display,sprites,skills}.rs`, README. Versões conferidas no crates.io; API do esp-hal lida na tag `esp-hal-v1.3.0`; pinos do painel da wiki oficial da Waveshare (DC 8, CS 9, CLK 10, MOSI 11, RST 12, BL 40).
- **NÃO compilado, NÃO testado em placa** (sem `espup`/Rust nesta máquina; não instalado). Sem DMA/render parcial. SSD1306 não tem 128×128 (sem caminho OLED). Fundo dos sprites ainda com grade fraca em algumas poses.
- `AGENTS.md` §5c e `CLAUDE.md` atualizados (firmware deixa de estar "vazio").

### 2026-12-15 — Claude Code — toolchain Rust/ESP instalada; build bloqueado pelo linker
- A pedido do usuário ("os dois"): instalados em `~/.cargo` e `~/.rustup` o Rust stable 1.100.1 (rustup-init oficial), `espup` 0.19.0 e `espflash` 4.7.0 (binários prontos do GitHub oficial) e a toolchain `esp` (Rust Xtensa 1.100.0.0 + LLVM + GCC xtensa-esp-elf) com `espup install --targets esp32s3`; criado `~/export-esp.sh`. Downloads em pasta própria da área temporária da sessão.
- `cargo build --release` em `src/firmware` falhou: `link.exe` resolve para o `link` do Git Bash (não existe MSVC). Falta o Visual Studio Build Tools (C++), que exige administrador; o usuário precisa rodar o `winget install` indicado no README. Removidos `target/` e `Cargo.lock` gerados na tentativa. Firmware continua NÃO compilado.

### 2026-12-16 — Claude Code — firmware compila; robô procedural; simulador PC
- Instalado (autorizado): Visual Studio Build Tools 2022 (C++), via winget. Firmware: `cargo build --release` OK (0 erros) para xtensa-esp32s3; correções: `esp-backtrace` com feature `println` + `esp-println` (uart) no `Cargo.toml`; GCC Xtensa no PATH. **Não gravado em placa.**
- A pedido do usuário (animação fluida, sem trocar imagens): novo `src/firmware/src/robo.rs` (robô em pixel art desenhado em código, animações por tempo); `display.rs` mistura duas cenas (Fade/Sweep/Slide) e amplia 4×; `sprites.rs` removido; `skills.rs`: efeitos de pose ajustados (engrenagem passou ao `robo.rs`). `assets/*.bin` e os scripts Python de sprites ficam como legado.
- Novo `src/simulador/` (crate Rust stable + minifb): roda a mesma lógica do firmware numa janela; modo `--folha`. Conferida a folha das 9 poses (mãos corrigidas).
- Pendências: teste em placa; ajustar `INVERTER`/`BGR`; `SkillMode` e `Skill::mode` sem uso (avisos).

### 2026-12-16 — Claude Code — robô vetorial por molas, skills novas, protocolo estendido
- Pedido do usuário (alta fidelidade, física, 6 skills): troca do pixel art por **desenho vetorial com anti-aliasing a 240×240** (`vec.rs`, `robo.rs`), animado por **molas** (`avatar.rs`: squash & stretch, bounce, "?" elástico, piscada de 2 quadros, varredura ciano, insight de 380 ms). `display.rs` perdeu as transições por troca de cenas; fundo azul-marinho como na folha 2.
- `skills.rs`: Pomodoro (START/PAUSE/STOP, livro, sinos, REST com Zzz), Voz, Clima (óculos/guarda-chuva/raio, temperatura), Alarme (tremor, sinos), Monitor (CPU/TEMP/BAT, suor, bateria piscando) e **Pet** (fome/humor/descanso). `protocol.rs`: `VOICE:*`, `POMODORO:START|PAUSE|STOP`, `MONITOR:*`, `WEATHER:<tipo>:<temp>`, `ALARM:TRIGGER:*`, `PET:*`. Dependência nova: `libm`.
- Firmware compila (0 erros); simulador atualizado (teclas novas, `--folha` com 11 poses; render ~0,6 ms/quadro no PC). **Sem teste em placa; desempenho no ESP32 não medido.**
- Não feito: Slint/LVGL e `app.slint` (não verificados para ESP32 `no_std`); `prepare_sprites_v2.py` não foi reescrito (o robô não usa mais sprites). O arquivo `sprites/j-OIiziH3EIgrZGP.jpg` citado pelo usuário não existe nessa pasta.

### 2026-12-16 — Claude Code — robô refeito a partir de medidas da referência
- Instalado (autorizado, só em pasta temporária isolada da sessão): `vtracer` (venv). Não usado na saída final: a referência `robo-pixelado-2.jpeg` tem o robô com ~85 px, então a vetorização saía em blocos; em vez disso medi proporções e paleta no recorte ampliado e refiz `robo.rs` (cabeça/visor arredondados, gola e placa do peito, braços em manga com punho, botas em bloco, grade de fundo azul-petróleo, `BG` agora (40,62,86)). Comparação lado a lado conferida só visualmente (idle). Firmware e simulador compilam; sem teste em placa.

### 2026-12-16 — Claude Code — Robô refeito como BUSTO e adaptado à tela real
- **Tarefa:** a pedido do usuário ("prossiga" após comparar as folhas 3 e 4; "faça o avatar sabendo da qualidade" do display), `robo.rs` virou busto (cabeça + ombros) seguindo `robo-pixelado-4.jpeg`: olhos em anel com pupila e brilho, visor com reflexos, orelhas com faixa ciano, antena com base, mãos por IK. Nova pose `Shock` (surpreso), parâmetros de pálpebra (`LID/LIDT`) e prop `LENTES` (modo foco).
- **Adaptação ao painel (GC9A01 Ø32,4 mm, 240×240 ≈ 7,4 px/mm; dado de `DIMENSOES.md`):** textos em fonte 7×13/8×13 (≥ ~1,7 mm), placa escura atrás das informações, balão e anéis dentro do círculo útil, fundo sólido (RGB565 faz faixas em degradê escuro), `SPI_MHZ` configurável (40 MHz; 80 MHz não verificado).
- **Arquivos:** `src/firmware/src/{robo,avatar,skills,display,main}.rs`, `src/simulador/src/main.rs` (`--folha` 4×4 e `--skills`).
- **Verificação:** simulador e firmware compilam (EXIT 0); folhas conferidas visualmente (comparação por inspeção, não pixel a pixel). Render no PC ≈ 1,15 ms/quadro. **Não testado em placa; desempenho no ESP32 não medido; inversão/ordem de cor do GC9A01 a ajustar na 1ª imagem.**
- **Pendências:** README ainda descreve o robô de corpo inteiro em alguns trechos; Slint/`app.slint` não entregue.

### 2026-12-16 — Claude Code — Avatar passa a usar os pixels da folha de referência 4
- **Tarefa:** a pedido do usuário ("eu quero igual a referência", "quero cada detalhe"), o robô vetorial foi substituído pelos próprios quadros de `robo-pixelado-4.jpeg`: recorte por quadro, redução para a grade nativa (≈ 2,6 px → 128×120), fundo achatado e 48 cores quantizadas (`extrai4.py`, no scratchpad; saída em `hardware/modelo/avatar/sprites_ref4/`). 9 quadros RGB565 (≈ 276 KB) em `src/firmware/assets/ref4/`, módulo `quadros.rs`.
- **Movimento por código:** mola (squash/stretch, giro, respiração, salto), transição por mistura entre quadros, piscada por compressão da caixa dos olhos (quadros 0, 1, 3). Props em vetor só para o que a folha não tem (chuva, sol, sino, coração, ampulheta, óculos escuros, raio...). Poses sem quadro próprio: Understood→surpreso, Searching→foco, Sleepy→neutro de olhos fechados, Happy→feliz.
- **Limite:** só existem as 9 poses da folha; expressões novas pedem arte nova. Fundo plano (as faixas do fundo da folha foram descartadas).
- **Verificação:** simulador e firmware compilam; comparação visual com a folha (não pixel a pixel). Render no PC ≈ 0,3 ms/quadro; ESP32 não medido. Sem teste em placa.
- **Arquivos:** `src/firmware/src/{robo,quadros,main}.rs`, `src/simulador/src/main.rs`, `src/firmware/assets/ref4/*`, `hardware/modelo/avatar/sprites_ref4/*`. `vec.rs` segue em uso pelos props e pelas skills. O simulador novo fica em `src/simulador/target_vis/release/` (o `target/` estava com o .exe em uso).

### 2026-12-16 — Claude Code — Animações e transições mais variadas
- **Tarefa:** a pedido do usuário. Transição coreografada (fecha o olho, troca de quadro, abre o olho, 240 ms); impulso de entrada próprio por destino (inclina ao ouvir, pulinho ao se assustar/entender, assente ao falar, solta o ar ao voltar ao neutro); balanço da cabeça no erro; cabeça que pesa no sono; olhar (deslocamento dos olhos) nos quadros de olhos redondos; comportamentos ociosos sorteados a cada 2,5–6,5 s (olhar para os lados, curioso, assentir, pulinho, piscada dupla, suspiro).
- **Arquivos:** `src/firmware/src/{avatar,robo}.rs`, `src/simulador/src/main.rs` (modo `--trans`).
- **Verificação:** simulador e firmware compilam; tiras de transição conferidas visualmente. Animação ao vivo e desempenho no ESP32 não verificados; sem teste em placa.

### 2026-12-16 — Claude Code — Efeitos (VFX) separados do boneco, sem lâmpada
- **Tarefa:** a pedido do usuário. Os quadros foram limpos de todo efeito (engrenagens, setas orbitais, ondas, brilhos, tracinhos, "?" de cima, ícone de bateria): o que não estava ligado ao corpo foi removido por componentes conectados, e o que estava colado, por caixas (`extrai4.py`). Os efeitos agora são desenhados em código, em pixel art na grade do boneco (`src/firmware/src/fx.rs`): engrenagens que giram sozinhas e fixas na tela, setas orbitando a antena, ondas ao ouvir, tracinhos de susto, brilhos de sucesso, tracinhos e ondinhas da fala, "?" flutuante e bateria piscando. A lâmpada foi removida (prop e vínculo com "entendi").
- **Verificação:** simulador e firmware compilam; folha conferida visualmente. Animação ao vivo e ESP32 não verificados.

### 2026-12-16 — Claude Code — Ampulheta em pixel art, som no ouvido, bateria sem piscar
- **Tarefa:** a pedido do usuário. Ampulheta em pixel art (`fx::ampulheta`: areia âmbar desce em 6,5 s, fio pelo gargalo, vira em 0,45 s); ondas de "ouvindo" agora chegam à orelha (arcos de fora para dentro, centro na tampa da orelha); o ícone de bateria deixou de piscar (barra única fixa). O piscar natural dos olhos do robô não foi alterado.
- **Verificação:** simulador e firmware compilam; conferido em imagem estática. Sem teste ao vivo nem em placa.

### 2026-12-16 — Claude Code — Transição por movimento de pixels e revisão das animações
- **Tarefa:** a pedido do usuário. Revisão por tiras de quadros (novo modo `--anim` no simulador). Problemas achados e corrigidos: "falando" alternava entre dois rostos (agora a boca abre/fecha dentro do próprio quadro); "Z" do sono era vetorial (agora pixel art, `fx::zzz`); ampulheta, engrenagens e tracinhos de susto aumentados; ondas recentradas na orelha. Transição entre poses agora por movimento de pixels (320 ms): onda da esquerda para a direita em que linhas de pixels deslizam e alguns sobem, trocando de quadro no ponto de maior deslocamento.
- **Verificação:** simulador e firmware compilam; conferido por tiras de quadros, não ao vivo. Sem teste em placa; custo da transição no ESP32 não medido.

### 2026-12-16 — Claude Code — Pensando coçando o queixo, gole, óculos com mão, joinha, bateria fraca
- **Tarefa:** a pedido do usuário. Pensando: a mão coça o queixo (deformação local do quadro) e a cabeça fica calma; órbita da antena com pontas de seta. Confuso: "?" maior, fino, com balanço de pêndulo. Surpreso: engole (garganta e lábio descem, pomo de adão em pixel art, queixo acompanha). Foco: o óculos desce e uma mão (pixel art) sobe, empurra a ponte e recua, com brilho nas lentes; o óculos de sol usa a mesma mão. Sucesso: o robô não pula mais, a mão do joinha bombeia. Bateria fraca: sem piscada; cochila (cabeça cai e leva um tranco) e a barra da bateria esvazia de 3 a 0, vermelha no fim.
- **Limites conhecidos:** a mão do joinha fica na borda da tela redonda e é parcialmente cortada pela máscara; a deformação da mão no "pensando" também mexe um pouco no que está em volta. Conferido por tiras de quadros, não ao vivo; sem teste em placa.

### 2026-12-16 — Claude Code — Mãos como camadas rígidas (sem distorcer o robô)
- **Tarefa:** a pedido do usuário. As deformações locais da mão (pensando e joinha) distorciam o corpo em volta. Agora cada mão é uma camada de pixel art recortada do quadro (`hardware/modelo/avatar/sprites_ref4`, `maos.py` no scratchpad), com o corpo preenchido por baixo (propagação do vizinho mais próximo) e movida como peça rígida (translação + giro em torno do pulso): pensando = varre o queixo em rajadas com pausas; joinha = duas bombeadas e pausa; no sucesso o busto desloca-se um pouco para dentro do círculo útil. A mão que arruma o óculos foi refeita do zero em pixel art (indicador, dedos dobrados, polegar, manga ciano, contorno e sombreado automáticos) e entra, empurra a ponte e sai. Arquivos: `quadros.rs` (`CAMADAS`), `robo.rs` (`sobrepoe`, `mao_sobre`, `mao_oculos`), `assets/ref4/m*.bin`.
- **Verificação:** simulador e firmware compilam; conferido por tiras de quadros, não ao vivo; sem teste em placa. Restos do recorte e sombreado da mão do pensando só foram vistos em imagem pequena.

### 2026-12-16 — Claude Code — Mãos articuladas em camadas, boca que fecha ao engolir, piscada sem "caixa preta"
- **Tarefa:** a pedido do usuário. Cada mão virou uma cadeia de 3 camadas articuladas (antebraço > mão/punho > dedos/polegar), cada uma com pivô próprio; o giro do pai arrasta os filhos e cada filho ainda gira por conta própria (`Rig`/`filho` em `robo.rs`; recorte por polígonos em `maos2.py` no scratchpad; camadas `m20..m82.bin`). A área coberta por camadas de cima é preenchida na camada de baixo para não abrir buracos. Pensando: pulso varre o queixo e os dedos tamborilam; joinha: antebraço inclina, punho sobe e polegar balança; óculos: antebraço, mão e indicador desenhados separados. Surpreso: a boca fecha ao engolir e reabre depois (compressão da boca sobre uma placa limpa). Piscada: o olho agora se fecha sobre uma placa do visor sem olhos (`p0/p1/p3/p5.bin`), em vez de um cinza chapado que parecia PNG de fundo preto.
- **Verificação:** simulador e firmware compilam; conferido por tiras de quadros, não ao vivo; sem teste em placa. As placas têm leves emendas em alguns quadros (conferidas só em imagem pequena); custo por pixel das camadas no ESP32 não medido.

### 2026-12-16 — Claude Code — Camadas de mão só com pixels da mão
- **Tarefa:** a pedido do usuário (a mão mexia em partes do rosto/queixo). O corte da camada dos dedos do quadro 2 era um retângulo que incluía a faixa do queixo; foi trocado por polígonos justos em volta de cada dedo/palma/antebraço, engordados 1 px para levar o contorno (`maos2.py` no scratchpad). Rosto, visor e queixo ficam fixos; só as camadas da mão se movem.
- **Verificação:** simulador e firmware compilam; conferido por tiras de quadros, não ao vivo nem em placa. Restos pequenos do corpo atrás da mão podem aparecer nas bordas quando ela gira.

### 2026-12-16 — Claude Code — Robô montado em camadas (cabeça, corpo, mãos, rosto, efeitos)
- **Tarefa:** a pedido do usuário ("faça com tudo, o corpo todo pra nada afetar quando mover"). Cada quadro foi dividido na linha do pescoço (`CORTE` em `quadros.rs`): CABEÇA (antena, orelhas, visor; silhueta em `assets/ref4/s0..s8.bin`) e CORPO (tronco, ombros, braços). Cabeça e corpo têm transformações independentes (`robo.rs::desenha`): a cabeça leva a mola cheia (squash, giro, deslocamento) e o tronco uma versão amortecida (50 % da escala, 30 % do giro). Ordem: mãos (articuladas, no referencial do corpo) > cabeça com rosto (olhos, boca, placas) > corpo. Garganta (quadro 3) é deformação do corpo; deslize do óculos (quadro 8), da cabeça. Quatro linhas acima do corte repetem a linha do pescoço, para a cabeça subir sem abrir buraco.
- **Verificação:** simulador e firmware compilam; tiras renderizadas no simulador (render ~1,0 ms/quadro no PC, antes ~0,3 ms; no ESP32 não medido). Não testado em placa.
- **Pendências:** quadro 2 (pensando) ainda tem restos poligonais sob o queixo, do preenchimento atrás da mão; braços dos quadros 5 e 6 continuam parte do corpo (sem camada própria).

### 2026-12-16 — Claude Code — Fundo atrás da mão reconstruído (camada só com pixels da mão)
- **Tarefa:** a pedido do usuário (o fundo se mexia junto com a mão). As camadas da mão do quadro 2 levavam um halo de queixo/pescoço (preenchimento por propagação + engorda de 1 px). Agora o fundo sob a mão (queixo, pescoço, ombro) é reconstruído a partir do quadro 0 alinhado por deslocamento (`fundo_de` em `maos2.py`, scratchpad) e fica parado no corpo/cabeça; antebraço e palma guardam só o que difere do fundo (mais o miolo), e os dedos finos usam o recorte justo, sem halo. A silhueta da cabeça do quadro 2 foi regerada (sumiram os restos poligonais sob o queixo).
- **Verificação:** simulador e firmware compilam; conferido em imagens ampliadas do simulador, não ao vivo nem em placa. Ainda não refeito do mesmo jeito: o fundo atrás da mão do joinha (quadro 4, sobre fundo liso) e os braços dos quadros 5 e 6.

### 2026-12-16 — Claude Code — Camadas da mão sem preenchimento de áreas ocultas (tecla 3, pensando)
- **Tarefa:** a pedido do usuário (o fundo por trás da mão ainda se mexia). Causa: cada camada de baixo (antebraço, palma) guardava uma área "preenchida" com a cor da mão sob as camadas de cima; ao girar os dedos, essa área aparecia como mancha clara. `particiona` em `maos2.py` agora grava só os pixels da própria peça (`reg=p`); o que fica exposto é o fundo reconstruído, parado.
- **Verificação:** simulador e firmware compilam; mapa de diferenças entre quadros do simulador mostra mudança só na mão/dedos/antebraço (mais o balanço da cabeça). Não testado ao vivo nem em placa.

### 2026-12-16 — Claude Code — Bordinha da mão (tecla 3) suavizada
- **Tarefa:** a pedido do usuário (leve borda clara ainda visível na mão). `fundo_de` em `maos2.py` agora ajusta o tom do fundo reconstruído linha a linha (só linhas claras, desvio máximo ±20) para não haver emenda com o queixo ao redor; o limiar de diferença da borda das camadas subiu de 45 para 70, para não levar pixels de queixo.
- **Verificação:** simulador e firmware compilam; conferido por imagem ampliada do simulador (8x). Não testado ao vivo nem em placa; se a borda ainda aparecer na janela, indicar o local exato.

### 2026-12-16 — Claude Code — Moldura clara nos dedos removida; captura da janela do simulador
- **Tarefa:** a pedido do usuário. Pela primeira vez a janela do simulador foi capturada ao vivo (`PrintWindow` só do processo do simulador iniciado pelo agente; sem instalar nada) e mostrou uma moldura clara de 1 px nas pontas dos nós dos dedos, sobra de queixo nos cantos do recorte. `maos2.py` agora descasca a borda da união das camadas da mão: tira pixels de borda iguais ao fundo reconstruído até chegar ao contorno escuro.
- **Verificação:** simulador e firmware compilam; 12 capturas ao vivo da região da mão (3x) sem a moldura. Não testado em placa.

### 2026-12-16 — Claude Code — Mão do "pensando" como sprite próprio com contorno novo
- **Tarefa:** a pedido do usuário (a mão deve ser um sprite de pixel separado, sem fundo que acompanhe o balanço). `maos2.py`: as camadas do quadro 2 usam só o recorte justo de cada peça; o contorno da silhueta (anel de 1 px da união das peças) é reescrito em escuro uniforme (20,34,52) onde estava claro/misturado com o queixo. Nenhum pixel de fundo viaja com a mão; o fundo (queixo, pescoço, ombro) fica no corpo, parado.
- **Verificação:** simulador e firmware compilam; 12 capturas ao vivo da janela do simulador (tecla 3 enviada por mensagem de janela), 3x, sem halo claro. Limites: serrilhado de giro em pixel art permanece; o contorno inferior do antebraço ficou pontilhado em alguns pontos. Não testado em placa.

### 2026-12-16 — Claude Code — decisão sobre a bateria (risco de não caber)
- Escolha delegada pelo usuário ("escolhe"). `hardware/DECISOES.md` (seção "Requisito de compra da célula"): plano A = 603040 só com desenho/medida do vendedor ≤ 6,3 × 31 × 41 mm com PCM e fita, pedido antes da compra, 2 unidades; plano B = célula 503035/502535 (não pesquisada; recalcular taxa de carga); descartados: esperar medir uma célula que provavelmente não cabe e PCM dobrado sob encomenda; gate: CAD só é fixado após medir a célula comprada. `hardware/COMPRAS.md` item 2 ajustado. Sem medidas novas; é decisão de projeto, provisória.
- Avatar (trabalho anterior da sessão, não registrado antes): sprites refeitos com extração por mediana no centro da célula (160 cores) e amostragem suave `SUAVE` em `robo.rs`; simulador compilou, firmware não recompilado com isso; mão do "pensando" ficou ruidosa com a amostragem suave (a investigar); janela do simulador fechou sozinha uma vez (causa não achada). Backup dos recursos anteriores na pasta temporária da sessão.

### 2026-12-16 — Claude Code — plano B da bateria pesquisado (LP503035)
- A pedido do usuário ("2"). Lida a especificação oficial PKCell LP503035 500 mAh (PDF da DigiKey, 9 páginas, aberto direto; o agente web-fetch não extraiu o texto): máx. 5,3 × 30,5 × 38,0 mm com PCM, carga máx. 250 mA (0,5 C), fios sem conector. Cabe no puck, mas a carga da placa (~500 mA) seria 1,0 C: exige reduzir a corrente (R3) ou descumprir o limite. Registrado em `hardware/mecanica/DIMENSOES.md` e `hardware/DECISOES.md`. Versão da Mouser não lida (timeout). Nenhuma célula foi comprada nem medida; o valor do R3 novo NÃO foi definido (fórmula do ISET sem fonte).

### 2026-12-16 — Claude Code — plano A da bateria: busca de vendedores da 603040
- A pedido do usuário ("a"). Buscas na web (4 consultas): nenhum datasheet de fabricante nem desenho com medidas máximas incluindo PCM para a 603040 de 800 mAh; só listagens (ampul.eu, Ufine, OpenELAB) com medidas nominais e capacidades divergentes (600–800 mAh; 5,8–6,0 mm). Um datasheet da Jauch (LP503040/LP603040) não foi achado. `hardware/COMPRAS.md` item 2: resultado e mensagem de consulta ao vendedor (em inglês) prontas; nada foi comprado nem enviado. Plano A segue dependente da resposta de um vendedor; plano B (PKCell LP503035) tem medidas oficiais mas exige carga ≤ 250 mA.

### 2026-12-16 — Claude Code — estimativa do R3 para o plano B da bateria
- A pedido do usuário ("prossiga"). Relido o datasheet do ETA6096 (pp. 1–3): só dois pontos de ISET (82 kΩ = 2 A; 150 kΩ = 1,2 A), sem fórmula. Ajuste com o terceiro ponto da Waveshare (360 kΩ ≈ 500 mA): R3 = 820 kΩ dá ≈ 220–243 mA (≤ 250 mA da PKCell LP503035) pelos dois ajustes testados. Terminação fixa em 130 mA limita a carga final com célula de 500 mAh. Estimativa, não fonte; precisa de medição. Registrado em `hardware/DECISOES.md` e `hardware/esquema/LIGACOES.md` §10. Nada soldado nem comprado.

### 2026-12-16 — Claude Code — mão ruidosa: amostragem suave desligada; firmware recompilado
- Causa do ruído na mão do "pensando": a amostragem bilinear nítida (`SUAVE`) sobre detalhe de 1 px. Com `SUAVE=false` (`robo.rs`) a mão sai limpa (comparado por captura de 8 quadros no simulador). Dentro da zona das mãos, `maos2.py` passou a usar a extração antiga (média), mais lisa; `q2/q4`, `m20..m42` e `s*.bin` regenerados e copiados para `assets/ref4/`, metadados de `CAMADAS` atualizados. Firmware recompilado com tudo: EXIT 0 (só compila; nada testado em placa nem medido no ESP32). Simulador: ~1,9 ms/quadro no PC medido com SUAVE ligado; sem ele deve ser menor (não remedido).

### 2026-12-16 — Claude Code — varredura, organização e catálogo da pasta
- A pedido do usuário. Varredura de tamanhos e conteúdo (repositório ~1,4 GB; ~805 MB são caches `target*` do Rust; 159 MB a variante T6.7). **Movidos (não apagados)** 27 arquivos para `archive/2026-12-16-organizacao/`, mesmos caminhos relativos: 6 `.blend1`, 4 versões antigas de `componentes_v06` e 17 `verif*.log`. Criada `docs/05 - Mapa do Projeto e Estado Atual.md` (estado, vigente × legado, pendências, como retomar). Atualizados `README.md`, `docs/00 - Início.md`, `AGENTS.md`, `CLAUDE.md` e o topo de `src/firmware/README.md` (diziam "sem malha 3D", "firmware vazio", "robô vetorial"). Não verificado: o conteúdo de `docs/01`, `03`, `alternativas-hardware` e `auditoria-hardware` foi só marcado como possivelmente desatualizado, não relido. Caches `target*` mantidos (aguardam decisão do usuário). Usuário enviou a mensagem do plano A ao(s) vendedor(es); aguardando resposta.

### 2026-12-16 — Claude Code — limpeza: apagado o que não serve mais
- A pedido do usuário ("apague oq n for mais util"). Apagados: caches `target/` do firmware e do simulador e `target_vis/` (todos com `CACHEDIR.TAG`, sem processo usando), 36 sprites antigos + `MANIFEST.txt` em `src/firmware/assets/` (sem referência no código), `m2/m4/m8.bin` de `assets/ref4/` e os auxiliares do LaTeX. ~807 MB liberados (1.378 → 571 MB). Mantidas as variantes 3D antigas e renders (documentos as citam). Verificação: simulador recompilado do zero, EXIT 0, folha renderizada (0,72 ms/quadro). Firmware ESP32 não recompilado após a limpeza (volta a compilar as dependências). `docs/05` atualizado.

### 2026-12-16 — Claude Code — renders antigos apagados
- A pedido do usuário. Primeiro conferi (folha de contato com um render de cada geração): v05/T9.5 = blocos cinza genéricos, "real"/v06 = carcaça T = 7,5, `render-topo` = círculo cinza de teste. Apagados os 47 PNG soltos de `hardware/mecanica/modelo3d/` e as pastas `web/` e `web_render/`. Mantidos os 9 renders de `variante_T6.7/` (atual), os `.blend`, STEP, STL e scripts das variantes antigas e `componentes_reais/` (não aberto um a um). Nota em `PARAMETROS-CARCACA.md`; `docs/05` atualizado. Menções antigas a esses arquivos no Registro ficam como histórico.

### 2026-12-16 — Claude Code — segunda rodada de limpeza
- A pedido do usuário. Verificados links `[[...]]` (nenhum quebrado). Apagados: `hardware/modelo/avatar/sprites/`, `prepare_sprites_v2.py`, `crop_sprites.py`, `__pycache__`, `avatar-preview.bak-20261215.html`, 8 renders `*-teste*.png` de `componentes_reais/`. Arquivados: 3 `comp_*_v1_20261215.py`. Pendentes de decisão do usuário: skills irrelevantes, renders `-medio`, intermediários de `sprites_ref4/`. Detalhes em `docs/05` §6.

### 2026-12-16 — Claude Code — poda das skills
- A pedido do usuário ("ss"). Das 24 skills de `.claude/skills/`, 12 sem relação com o projeto foram **movidas** (não apagadas) para `archive/2026-12-16-organizacao/.claude/skills/`: backend-api-database, color-palette-and-maps, data-visualization, desenvolvimento-software, emil-design-eng, frontend-design, frontend-web-application, git-project-workflow (o projeto não tem Git), html-css-accessibility, impeccable, javascript-development, ui-ux-pro-max. Ficam 12. Contagem corrigida em `AGENTS.md`, `README.md`, `docs/00`, `docs/01`, `docs/05`; nota no topo de `docs/03` (inventário histórico). Não verificado: se alguma das 12 mantidas cita as movidas; o Claude Code só recarrega as skills ao reiniciar a sessão.

### 2026-12-16 — Claude Code — intermediários do avatar apagados; pendência dos scripts
- A pedido do usuário ("prossiga"). Apagados de `hardware/modelo/avatar/sprites_ref4/`: `cab0..8.npy`, `seg2.npy`, `q2_orig.bin`, `q4_orig.bin`, `mao_oculos.png`, `maos_meta.txt` (nenhum script os carrega). Mantidos os `-medio` de `componentes_reais/` (citados em documentos). **Achado:** os scripts que geram os sprites (`extrai4c.py`, `maos2.py`, `sil.py`, `placas.py`, `split.py`) estão só na pasta temporária da sessão, fora do projeto; registrado em `docs/05` §7b. Não copiados ainda (caminhos fixos a ajustar).

### 2026-12-16 — Claude Code — scripts do avatar guardados no projeto e reprodutibilidade testada
- A pedido do usuário ("prossiga"). Copiados para `hardware/modelo/avatar/ferramentas/`: `extrai4c.py`, `maos2.py`, `placas.py`, `sil.py`; novo `atualiza_camadas.py` (o trecho que antes eu rodava solto para atualizar `CAMADAS` em `quadros.rs`) e `LEIA-ME.md` com a ordem. Dois caminhos absolutos removidos (`maos2.py`, `sil.py`); os originais da extração antiga foram copiados para `sprites_ref4/orig_media/`. **Testes:** extração do JPEG = `q*_orig.png` atuais (0 quadros diferentes); `maos2`+`placas`+`sil` numa cópia reproduzem os 31 `.bin` de `assets/ref4/` idênticos byte a byte; `atualiza_camadas.py` é idempotente (`quadros.rs` inalterado). Não copiado: `split.py` (experimento sem uso). `docs/05` §7b atualizado.

### 2026-12-16 — Claude Code — firmware recompilado do zero após a limpeza
- A pedido do usuário ("prossiga"). `cargo build --release` em `src/firmware` com o `target/` apagado: baixou e compilou as dependências, `Finished` em 1 min 52 s, EXIT 0, só 2 avisos (`ub`, `vb` não usadas em `robo.rs`). Confirma que a limpeza (sprites antigos, `m2/m4/m8.bin`, scripts) não quebrou o firmware. O `target/` voltou a 656 MB (regenerável). Continua sem teste em placa.

### 2026-12-16 — Claude Code — repositório Git criado (local) para subir o estado atual
- A pedido do usuário ("suba pro meu git o estado atual"). Antes não havia Git; `git init -b main` criado por pedido explícito. `.gitignore` ampliado (`target/`, `target_vis/`, `*.blend1`, `*.bak`, logs de build). Verificado: nenhum arquivo > 100 MB (maior: 38 MB, o `.blend` da T6.7), nenhum segredo encontrado por busca de padrões, ~815 arquivos. Observação: PDFs de datasheets de terceiros estão no repositório (preferir privado). `CLAUDE.md` e `docs/05` corrigidos (diziam "sem Git"). **Push NÃO feito**: falta a URL do repositório remoto vazio (o `gh` não está instalado e não tenho acesso ao Chrome).

### 2026-12-16 — Claude Code — gh instalado e estado enviado ao GitHub
- A pedido do usuário. Instalado o GitHub CLI 2.106.1 (`winget`, instalador com hash verificado); o usuário fez o login (`gh auth login --web`, escopos `repo`, `read:org`, `gist`). Criado o repositório **privado** `willyanschen/deskmind` e enviado o commit `4e245ed` (branch `main`, `origin` configurado). A sessão não enxerga o `gh` no PATH: usar `C:\Program Files\GitHub CLI\gh.exe`. Este registro foi escrito depois do push e **ainda não está commitado**.

### 2026-12-16 — Claude Code — equipe sem rótulo de colaborador
- A pedido do usuário ("todo mundo é igual no grupo"). Removido o "(colaborador)" de Nickolas Rodolphi e Thiago Andrade em `README.md` e `docs/01 - Handoff 3D e Baterias.md`. Nenhuma outra ocorrência no LaTeX nem nas notas. Não commitado nem enviado ao GitHub.

### 2026-12-16 — Claude Code — nota de handoff no cofre e scripts de build no projeto
- A pedido do usuário ("coloque tudo em obsidian pro próximo chat entender e suba pro git"). Criada `docs/06 - Handoff para o próximo chat.md` (decisões, pendências, regras, como trabalhar neste PC, o que não foi feito) e ligada em `docs/00`, `docs/05`, `AGENTS.md` e `CLAUDE.md`. Os scripts de build, que só existiam na pasta temporária da sessão, foram guardados em `src/ferramentas/` (`compilar-simulador.cmd`, `compilar-firmware.cmd`, com caminhos relativos; **não testados depois da cópia**). O rótulo "colaborador" já tinha sido removido (README e `docs/01`). Commit e push ao GitHub feitos em seguida.

- **Mensagem enviada pelo usuário** ao fornecedor (espessura da placa, R3, pino 1 do P1); aguardando resposta.
- **Pendências:** teste de RF (usuário); espessura real da tela; cinemática do dock.


## 2026-12-14 — Claude Code

- **Tarefa:** auditoria de hardware do produto (energia, pin map, proteções, áudio e
  encaixe no puck Ø58×20) com alternativas. Sem firmware, sem 3D, sem compilar LaTeX.
- **Arquivos:** criados `docs/auditoria-hardware.md`, `docs/encaixe-eletronico-3d.md` e
  `docs/alternativas-hardware.md`; alterados `docs/00 - Início.md` (links) e este registro.
  A pedido do usuário, `hardware/mecanica/DIMENSOES.md` recebeu 4 linhas novas da XIAO
  (antena FPC, U.FL, USB-C, pads BAT±) e a versão 2026-12-14. LaTeX e `DECISOES.md` não
  foram alterados. Também criada `docs/folha-medicao-mockup.md` (folha de medição,
  mockup e teste de RF) e linkada em `docs/00`.
  Segunda etapa da sessão (projeto da carcaça): criados
  `hardware/mecanica/PROJETO-CARCACA.md` e `hardware/mecanica/layout-v01/`
  (`layout_v01.py`, `topo_M.svg`, `topo_R.svg`). É proposta; `DECISOES.md` e D6 não foram
  alterados. O script não altera nada fora da pasta.
- **Verificação:** datasheets XIAO, MAX98357A e ICS-43434 extraídos com `pdftotext` e
  conferidos (páginas citadas); geometria e orçamento calculados em script. Dimensões do
  GC9A01, speaker, 503035 e MINI-1 vêm de busca na web (fonte secundária, a confirmar).
  Não testado: nenhuma medição física, nenhum teste de RF/térmica.
- **Pendências:** achados A-01 (antena FPC) e A-02 (pilha) sem decisão; registrar a antena
  e o USB-C em `DIMENSOES.md`; medir `td`, 603040, speaker e módulo GC9A01; decidir
  reamostragem do TTS (A-03).

## 2026-12-13 — OpenCode

- **Tarefa:** criar o protocolo de registro obrigatório para todos os agentes e
  o comando `/registrar-alteracao` do Claude Code.
- **Arquivos:** `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/00 - Início.md`,
  `docs/03 - Auditoria e Skills.md`, `docs/04 - Registro de Alterações.md` e
  `.claude/commands/registrar-alteracao.md`.
- **Verificação:** protocolo incluído no `AGENTS.md`, índice e README
  atualizados; comando criado em `.claude/commands/`.
- **Pendências:** testar o comando em uma sessão real do Claude Code.

## 2026-12-13 — OpenCode

- **Tarefa:** ordenar a equipe alfabeticamente e auditar as figuras da página 9
  do LaTeX.
- **Arquivos:** `AGENTS.md`, `README.md`, `docs/01 - Handoff 3D e Baterias.md`,
  `docs/RELATORIO-PESQUISA.md`, `latex/deskmind-pesquisa-planejamento.tex`,
  `latex/secoes/01-fundamentos.tex`, `latex/diagramas/arquitetura.tex`,
  `latex/diagramas/estados.tex`, `docs/03 - Auditoria e Skills.md`.
- **Verificação:** PDF recompilado em duas passagens: 31 páginas, 0 erros,
  0 overfull; página 9 conferida visualmente; equipe na ordem Douglas, Iago,
  Nickolas, Thiago e Willyans.
- **Pendências:** medir GC9A01 e 603040, validar GPIO, criar mockup/3D e BOM do
  produto; testar firmware e ponte.

## 2026-12-12 — OpenCode

- **Tarefa:** reconciliar documentação e decisões, criar a auditoria de Skills,
  limpar o repositório e compilar o LaTeX.
- **Arquivos:** `docs/03 - Auditoria e Skills.md`, `README.md`, `AGENTS.md`,
  `CLAUDE.md`, `docs/00 - Início.md`, `docs/01 - Handoff 3D e Baterias.md`,
  `docs/RELATORIO-PESQUISA.md`, `hardware/DECISOES.md`, `hardware/README.md`,
  `hardware/datasheets/LEIA-ME.md`, `latex/secoes/01-fundamentos.tex`,
  `latex/secoes/02-requisitos.tex`, `latex/secoes/04-hardware.tex`,
  `latex/secoes/06-produto.tex`, `latex/diagramas/arquitetura.tex`.
- **Verificação:** links/frontmatter/JSON validados; 24 Skills conferidas;
  backup antigo removido; `docs/02` e 10 datasheets movidos para
  `archive/2026-12-12-limpeza/`.
- **Pendências:** as mesmas lacunas físicas e elétricas registradas em
  `docs/01` e `hardware/DECISOES.md`.
