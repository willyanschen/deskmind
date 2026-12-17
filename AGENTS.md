# AGENTS.md — contexto do DeskMind

Instruções permanentes para qualquer agente de IA (Codex, opencode, Claude, etc.)
que trabalhe neste repositório. Leia antes de agir.

## 1. O que é o projeto

**DeskMind** é um pet digital de mesa com **ESP32-S3** que serve de interface de
voz para o PC. O dispositivo captura áudio, mostra expressões e conversa com uma
**ponte Python** no computador. A ponte faz ASR, LLM, validação e execução de
ações no Windows. O ESP32 é “burro de propósito”: não guarda chave de API nem
executa shell livre.

- **Uso:** aprendizagem e uso pessoal, sem fins comerciais.
- **Escopo:** documentação e planejamento; firmware e ponte ainda **não**
  implementados.
- **Fonte oficial:** o LaTeX em `latex/` e as notas em `docs/`.
- **Equipe:** Douglas Milani, Iago Felix, Nickolas Rodolphi, Thiago Andrade e
  Willyans Chen.

## 2. Leia primeiro

1. `docs/00 - Início.md` — índice do cofre Obsidian.
2. `docs/06 - Handoff para o próximo chat.md` — decisões, pendências, regras e como trabalhar neste PC.
   `docs/05 - Mapa do Projeto e Estado Atual.md` — estado, vigente × legado, pendências.
   `docs/04 - Registro de Alterações.md` — histórico obrigatório de mudanças.
3. `docs/01 - Handoff 3D e Baterias.md` — contexto técnico, baterias, modelo 3D,
   compatibilidade e próximos passos.
4. `docs/03 - Auditoria e Skills.md` — auditoria, inventário e guia do Claude.
5. `docs/RELATORIO-PESQUISA.md` — relatório completo.
6. LaTeX: `latex/secoes/04-hardware.tex` (BOM/alternativas),
   `latex/secoes/05-software.tex` (`sec:ponte` e `sec:extensoes`),
   `latex/secoes/06-produto.tex` (energia, mobilidade, dimensões).

## 3. Mapa do repositório

| Caminho | O que é |
|---|---|
| `docs/` | Notas Markdown (cofre Obsidian; `.obsidian/` na raiz) |
| `docs/04 - Registro de Alterações.md` | Histórico obrigatório de mudanças de qualquer agente |
| `latex/` | Documento oficial; não mover sem atualizar `\input` |
| `hardware/DECISOES.md` | Decisões de tela, placa, bateria, carga e gates |
| `hardware/datasheets/` | PDFs por grupo (placas, telas, áudio, energia) + `LEIA-ME.md` |
| `hardware/modelo/` | Pranchas JPEG em `dock/` e `avatar/` |
| `hardware/mecanica/` | `DIMENSOES.md` (fonte de cotas) + `BRIEFING-3D.md` |
| `hardware/esquema/` | `ESQUEMA.md` (energia, pin map, proteções e gates) |
| `src/firmware/` | Firmware Rust (compila; nunca testado em placa); sprites em `assets/ref4/` |
| `src/simulador/` | Simulador do avatar no PC (mesmo código do firmware) |
| `src/bridge/` | Reservado à ponte Python (vazio) |
| `archive/` | Material histórico fora do fluxo atual; não é fonte vigente |
| `.claude/skills/` | 12 Skills locais; fonte compartilhada por OpenCode e Claude Code |
| `.claude/commands/` | Comando `/registrar-alteracao` do Claude Code |

## 4. Decisões e premissas atuais

- **Arquitetura:** cliente leve (ESP32) + ponte no PC (Python). WebSocket por
  Wi-Fi; USB-C **só para carga** no MVP.
- **Segurança:** o LLM propõe JSON; a ponte valida; allowlist explícita; sem shell
  livre; DPAPI/Credential Manager para chaves; confirmação em camadas.
- **Rede:** Wi-Fi + WebSocket entre DeskMind e a ponte; USB-C é só carga no MVP.
- **Voz:** ASR no PC (Whisper.cpp/Vosk); wake word no dispositivo (ESP-SR);
  TTS no PC (Piper). Nuvem é opt-in.
- **Muse:** o Muse Charm e o agente Muse são produtos fechados; o Muse Gadgets
  SDK é Apache 2.0, mas conecta ao cloud da Meta. Modelos com pesos abertos
  (Glimmer/Spark Open) têm licenças próprias. Muse é provedor externo opcional,
  não a IA local padrão; o padrão permanece Ollama.
- **Hardware de bancada:** ESP32-S3-DevKitC-1 N16R8, display ST7789V2 1,69",
  mic INMP441, amp MAX98357A, alto-falante 8 Ω 3 W, TP4056, LiPo 603450
  1200 mAh.
- **Produto (provisório):** placa Waveshare ESP32-S3-LCD-1.28 (MCU + GC9A01 1,28" redonda +
  carregador ETA6096; troca de 2026-12-14, substitui XIAO + módulo de tela), ICS-43434,
  MAX98357A, LiPo 603040 800 mAh, puck Ø 60 × 22 mm e dock passivo. **Carga:**
  ETA6096 da placa Waveshare (V1.1: R3 = 360 kΩ = 500 mA, confirmado pela Waveshare por e-mail em 2026-12-15; a revisão V1.0 era 1 A); o BQ24074 fica arquivado
  como alternativa para recarga rápida com *boost* 5 V. Ver
  `hardware/DECISOES.md`.
- **Bateria:** a **603450 não cabe** no puck de Ø interno ~56 mm (diagonal
  60,5 mm); fica só na bancada, fora do gabinete. No produto, **603040**
  (diagonal 50 mm); a 18650 só em dock/corpo maior.
- **Modelo 3D:** existe um **blockout** (envelopes, não modelo final) em `hardware/mecanica/modelo3d/` (`.blend`/`.stl`, puck e dock, gerados no Blender) e duas pranchas 2D de referência; há também CAD paramétrico (`cad_v05.py`, `cad_dock_v05.py`, CadQuery) com STEP, STL de impressão e montagem no Blender (`montagem_v05.py`); **sem protótipo impresso nem eletrônica detalhada**.
  O “boneco” da prancha de expressões é o avatar da tela, não a carcaça.
  **Toda cota do modelo vem de `hardware/mecanica/DIMENSOES.md`**, com fonte
  oficial ou medição; é proibido escalar o JPEG ou inventar medida.

## 5. Estado atual e lacunas

- O LaTeX compila em **31 páginas**, sem erros nem overfull (underfull benignos).
- BOM, alternativas, mobilidade, ponte e funcionalidades estendidas já estão no
  LaTeX.
- **Lacunas:** modelo 3D só em blockout (sem STEP); ~~espessura, R3/ISET~~ resolvidos em 2026-12-15 (STEP oficial: placa até o topo dos headers 7,9 mm, 6,7 mm sem eles; carga 500 mA); MX1.25 resolvido pelo esquema V1.1 (J2 pino 1 = VBAT, pino 2 = GND; falta conferir qual é o pino 1 no conector físico), teste de RF; orçamento de GPIO fechado em `ESQUEMA.md`; recarga
  lenta (~8 h) aceita no MVP; pilha interna do puck; medir a 603040.
- Decisões e gates em `hardware/DECISOES.md`; esquema em
  `hardware/esquema/ESQUEMA.md`. O LaTeX diferencia a **BOM de bancada**
  (603450/TP4056) do **produto compacto** (Waveshare ESP32-S3-LCD-1.28, 603040, puck Ø60×22 e
  carregador da placa). O LaTeX já descreve a Waveshare (recompilado em 14/12).

## 5b. Estado do modelo 3D em 2026-12-15

- **Placa Waveshare:** geometria do STEP OFICIAL (`hardware/mecanica/componentes_reais/comp_wav2.py`) com a foto oficial como textura (`tex_wav.py`). Sem os headers: 6,7 mm de espessura (com eles, 7,9 mm). A placa real é azul.
- **Variante do puck T=6,7** em `hardware/mecanica/modelo3d/variante_T6.7/` (H = 15,4 mm; os v0.6 de T=7,5 seguem intactos): placa do STEP, dock, montagem Blender, flex do mic com a cabeça oficial 4,40 mm (TDK AN-000088).
- **Bateria 603040:** pela foto do vendedor, com PCM em fita o conjunto passa de ~52 mm de comprimento (diagonal ~60 mm > Ø interno ~56 mm): RISCO de não caber; medir a célula real.
- **Pinagem:** H1/H2 e J2 (pino 1 = VBAT) em `hardware/esquema/ESQUEMA.md` (anexo). Pino 1 físico de H1/H2: NÃO verificado.

## 5c. Firmware Rust (rascunho, 2026-12-15)

- Por **pedido explícito do usuário**, `src/firmware/` agora tem um firmware Rust (`esp-hal` 1.3, `no_std`): avatar animado (piscadas, respiração, transições), protocolo serial `CMD:...` e Skills (Pomodoro, Chat, Clima, Alarme, Hardware). **Compila (2026-12-16), mas não foi testado em placa.** O robô agora é **sprite em pixel art em camadas** (9 quadros de `robo-pixelado-4.jpeg` em `assets/ref4/`, mãos articuladas, molas; `robo.rs`/`quadros.rs`/`fx.rs`/`avatar.rs`); `vec.rs` ficou para efeitos. Simulador no PC em `src/simulador/`. Detalhes e limitações em `src/firmware/README.md`.
- Só os `.bin` fora de `assets/ref4/` (`prepare_sprites_v2.py`) são legado; os de `assets/ref4/` são os usados. `src/bridge/` continua vazio.
- Pinos do painel da Waveshare vêm da wiki oficial (DC 8, CS 9, CLK 10, MOSI 11, RST 12, BL 40). Comandos pela USB-C (USB-Serial-JTAG).

## 6. Comandos úteis

Compilar o documento (dentro de `latex/`, duas passagens):

```powershell
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
```

Verificar o resultado no log:

```powershell
Select-String -Path deskmind-pesquisa-planejamento.log -Pattern "Output written|^!|Overfull|Underfull|LaTeX Warning"
```

`latexmk` não funciona aqui (falta Perl). O exit code do `pdflatex` no PowerShell
não é confiável; confira o `.log`.

## 7. Convenções

- LaTeX: macros `\conf`, `\secund`, `\estim`, `\pend`; colunas `L`, `C`, `P`;
  bibliografia manual em `thebibliography` (sem biber/bibtex).
- Markdown/Obsidian: YAML frontmatter, wikilinks `[[...]]`, uma nota por assunto
  quando fizer sentido; links relativos para arquivos fora do cofre.
- Datasheets: pastas por grupo (`placas/`, `telas/`, `microfones/`,
  `amplificadores/`, `carregadores/`, `baterias/`) e arquivo = peça em
  minúsculas; a opção (1 = principal) fica no índice
  `hardware/datasheets/LEIA-ME.md`.
- Não mover `latex/` sem atualizar os `\input` e os caminhos de `imagens/`.
- Modelo 3D: registrar toda cota em `hardware/mecanica/DIMENSOES.md` com fonte
  (`oficial`, `medido`, `estimado` ou `projeto`). Datasheet de controlador/CI não
  define módulo/breakout; nesses casos, usar desenho do fabricante ou medição.
  Imagem JPEG não é fonte de escala.

## 8. O que não fazer

- **Não** usar o cofre Obsidian `HACKIES 2026`; ele é de outro projeto.
- **Não** inventar medidas, datasheets, preços, fontes, DOIs ou resultados.
- **Não** tratar as pranchas 2D como malha 3D pronta.
- **Não** commitar chaves, tokens, `.env` ou dados pessoais.
- **Não** adicionar firmware/ponte “de exemplo” sem pedido explícito; o escopo
  atual é documentação.
- **Não** alterar a arquitetura de segurança (shell livre, chave no ESP32) sem
  decisão registrada.

## 9. Como atualizar a documentação

1. Atualize a fonte oficial no LaTeX e/ou a nota em `docs/`.
2. Se mudar uma decisão, registre o motivo e a alternativa descartada.
3. Recompile o LaTeX (2 passagens) ao encerrar a etapa, salvo quando a instrução
   vigente proibir a compilação durante a preparação documental.
4. Atualize `docs/00 - Início.md` se criar/renomear notas.
5. Atualize este `AGENTS.md` se mudar caminhos, comandos ou premissas.
6. Registre a alteração em `docs/04 - Registro de Alterações.md`.

## 10. Registro obrigatório em Obsidian

Toda sessão de **OpenCode, Claude Code, Codex ou pessoa** que alterar o projeto
deve atualizar `docs/04 - Registro de Alterações.md` antes de encerrar.

- Adicione a entrada no topo da seção “Registros”; não apague o histórico.
- Informe: data ISO, agente, tarefa, arquivos, verificação e pendências.
- Se só houve leitura/auditoria, registre “sem alterações”.
- Se o Git existir, confira `git status --short` e `git diff --stat`.
- Sem Git, liste apenas os arquivos realmente tocados.
- Nunca registre segredos, tokens, senhas, `.env` ou dados pessoais.
- No Claude Code, o comando é `/registrar-alteracao`.

## 11. Contexto mínimo para retomar

> O DeskMind é um pet digital ESP32-S3 + ponte Python. O LaTeX tem 31 páginas,
> compiladas em 12/12 e recompiladas em 14/12 (já com a Waveshare). Placa, bateria e puck: Waveshare
> ESP32-S3-LCD-1.28 (troca de 14/12), 603040 e puck Ø60×22. Há um blockout 3D (puck e dock) em `hardware/mecanica/modelo3d/`; o detalhado e o STEP não existem.
> O D4 foi reaberto pela troca (carga do ETA6096); o próximo passo é detalhar o esquema
> elétrico, depois o mockup/3D e o teste online.
