# DeskMind

Pet digital de mesa com **ESP32-S3** que serve de interface de voz para o PC.
O dispositivo captura áudio, mostra expressões e conversa com uma **ponte Python**
no computador; a ponte transcreve, planeja, valida e executa ações no Windows.

Projeto de **aprendizagem e uso pessoal**, sem fins comerciais.

## Status (2026-12-16)

- Documentação de pesquisa e planejamento: **31 páginas** em LaTeX (compilada em 14/12).
- Produto: Waveshare ESP32-S3-LCD-1.28, ICS-43434, MAX98357A, puck Ø60 (variante T = 6,7 mm).
- **Modelo 3D:** CAD paramétrico (CadQuery), dock e montagem no Blender prontos; **nada impresso**.
- **Firmware Rust e simulador no PC:** existem e compilam; **nunca rodaram na placa**. Ponte Python: não iniciada.
- **Bateria em espera:** a 603040 provavelmente não cabe; pedido de desenho a vendedores enviado em 16/12, sem resposta.
- Esquema elétrico: `hardware/esquema/ESQUEMA.md`. **Para entender tudo e o momento atual:**
  `docs/05 - Mapa do Projeto e Estado Atual.md`.

## Equipe

- Douglas Milani
- Iago Felix
- Nickolas Rodolphi (colaborador)
- Thiago Andrade (colaborador)
- Willyans Chen

## Estrutura do repositório

| Caminho | Conteúdo |
|---|---|
| `docs/` | Notas do projeto em Markdown (cofre Obsidian) |
| `docs/00 - Início.md` | Índice geral (comece por aqui) |
| `docs/05 - Mapa do Projeto e Estado Atual.md` | Mapa das pastas (vigente × legado), estado e pendências |
| `docs/01 - Handoff 3D e Baterias.md` | Contexto técnico, baterias, modelo 3D e compatibilidade |
| `docs/04 - Registro de Alterações.md` | Histórico obrigatório de mudanças de qualquer agente |
| `docs/RELATORIO-PESQUISA.md` | Relatório de pesquisa e planejamento |
| `docs/03 - Auditoria e Skills.md` | Auditoria, inventário das Skills e guia do Claude Code |
| `latex/` | Documento oficial em LaTeX (fonte e PDF) |
| `hardware/DECISOES.md` | Decisões de tela, placa, bateria, carga e gates |
| `hardware/datasheets/` | 10 datasheets ativos em PDF por grupo + índice `LEIA-ME.md` |
| `archive/` | Material histórico fora do fluxo atual, com README de origem |
| `hardware/modelo/` | Pranchas de referência: `dock/` e `avatar/` |
| `hardware/mecanica/` | `DIMENSOES.md` (cotas oficiais/medidas) + `BRIEFING-3D.md` |
| `hardware/esquema/` | `ESQUEMA.md` (energia, pin map, proteções e gates) |
| `src/firmware/` | Reservado para o firmware do ESP32 (vazio) |
| `src/bridge/` | Reservado para a ponte Python (vazio) |
| `.claude/skills/` | 12 Skills locais; fonte compartilhada por OpenCode e Claude Code |
| `.claude/commands/` | Comando `/registrar-alteracao` para atualizar o histórico |

## Documento oficial

- Fonte: [`latex/deskmind-pesquisa-planejamento.tex`](latex/deskmind-pesquisa-planejamento.tex)
- PDF: [`latex/deskmind-pesquisa-planejamento.pdf`](latex/deskmind-pesquisa-planejamento.pdf)

Compilar (dentro de `latex/`, duas passagens):

```powershell
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
```

`latexmk` não está disponível neste ambiente (falta Perl).

## Contexto para outras IAs

- **Agentes/Codex/opencode:** leia [`AGENTS.md`](AGENTS.md).
- **Claude Code:** inicie na raiz e leia [`CLAUDE.md`](CLAUDE.md), que importa
  `AGENTS.md`; as Skills ficam em `.claude/skills/`.
- **Índice humano e Obsidian:** [`docs/00 - Início.md`](docs/00%20-%20In%C3%ADcio.md).
- **Guia de início e inventário de Skills:** [`docs/03 - Auditoria e Skills.md`](docs/03%20-%20Auditoria%20e%20Skills.md).
- **Histórico de mudanças:** [`docs/04 - Registro de Alterações.md`](docs/04%20-%20Registro%20de%20Altera%C3%A7%C3%B5es.md); no Claude Code, use `/registrar-alteracao`.

## Observações

- `hardware/datasheets/` tem cerca de **67 MB** em PDFs ativos; o arquivo de
  limpeza guarda mais 10 PDFs de alternativas descartadas (~13,6 MB).
- `.claude/skills/` contém ferramentas locais de apoio; pode ser ignorado por
  quem só quer o contexto do DeskMind.
- Nenhum segredo, chave de API ou dado pessoal deve ser commitado.
