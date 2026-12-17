---
title: "DeskMind — Início"
aliases:
  - Início DeskMind
  - MOC DeskMind
tags:
  - deskmind
  - indice
projeto: DeskMind
status: em-andamento
atualizado: 2026-12-16
---

# DeskMind — Início

Pet digital de mesa com **ESP32-S3** que serve de interface de voz para o PC.
O dispositivo captura áudio e mostra expressões; a **ponte Python** no PC faz
ASR, LLM, validação e execução. Uso pessoal e aprendizagem, sem fins comerciais.

## Comece por aqui

| Nota | Conteúdo |
|---|---|
| [[06 - Handoff para o próximo chat]] | **Para retomar sem memória:** decisões, pendências, regras e como trabalhar neste PC |
| [[05 - Mapa do Projeto e Estado Atual]] | **Comece aqui:** estado atual, mapa vigente × legado e pendências |
| [[01 - Handoff 3D e Baterias]] | Contexto técnico, baterias, modelo 3D, compatibilidade e próximos passos |
| [[04 - Registro de Alterações]] | Histórico obrigatório de mudanças de OpenCode, Claude e Codex |
| [[DECISOES]] | Decisões de tela, placa, bateria, carga, puck e gates |
| [[DIMENSOES]] | Registro de cotas oficiais/medidas para o modelo 3D |
| [[BRIEFING-3D]] | Contrato do modelo 3D para o Claude/Blender |
| [[ESQUEMA]] | Árvore de energia, pin map, proteções e gates elétricos |
| [[RELATORIO-PESQUISA]] | Relatório de pesquisa e planejamento (Markdown) |
| [[03 - Auditoria e Skills]] | Auditoria, inventário das Skills (24 originais; 12 mantidas desde 16/12) e guia de início do Claude Code |
| [[LEIA-ME]] | Índice dos datasheets por grupo e convenção de nomes |
| [[auditoria-hardware]] | Auditoria de energia, pin map, áudio e proteções (2026-12-14) |
| [[encaixe-eletronico-3d]] | Encaixe dos componentes no puck: topo, altura e keep-outs |
| [[alternativas-hardware]] | Alternativas e recomendações para cada problema encontrado |
| [[folha-medicao-mockup]] | Folha de medição, mockup de papelão e teste de RF (gate D6) |
| [[PROJETO-CARCACA]] | Proposta da carcaça: layout interno, botões, abertura para manutenção e dock |
| [[PARAMETROS-CARCACA]] | Tabela de cotas da carcaça (v0.4) para modelar; `T` e antena em aberto |
| [[roteiro-teste-placa-rf]] | Roteiro de teste da placa Waveshare: espessura, carga, RF e pinos |
| `hardware/mecanica/modelo3d/` | Blockout 3D (`.blend`, `.stl`), script paramétrico e relatório de encaixe |

## Documento oficial (LaTeX)

- Fonte: [deskmind-pesquisa-planejamento.tex](../latex/deskmind-pesquisa-planejamento.tex)
- PDF: [deskmind-pesquisa-planejamento.pdf](../latex/deskmind-pesquisa-planejamento.pdf)
- Seções-chave: `04-hardware.tex` (BOM/alternativas), `05-software.tex`
  (`sec:ponte` e `sec:extensoes`), `06-produto.tex` (energia/mobilidade/3D).

## Modelo 3D e referências

- [Modelo DeskMind (dock dobrável)](../hardware/modelo/dock/modelo-dock.jpeg)
- [Robô Pixelado (expressões)](../hardware/modelo/avatar/robo-pixelado.jpeg)
- Malha 3D existe: CAD, STEP, STL e montagem Blender em `hardware/mecanica/modelo3d/` (variante atual: `variante_T6.7/`). Nada impresso.

## Contexto para IAs

- [AGENTS.md](../AGENTS.md) — instruções permanentes e mapa do repositório.
- [CLAUDE.md](../CLAUDE.md) — instruções curtas; importa `AGENTS.md`.
- `.claude/skills/` — 12 Skills compartilhadas por OpenCode e Claude Code.
- `.claude/commands/` — comando `/registrar-alteracao` para atualizar o histórico.
- Regra: o LLM propõe; a ponte valida. Sem shell livre; allowlist; DPAPI.

## Estado rápido

- LaTeX: **31 páginas**, compilado em 2026-12-12 sem erros nem overfull
  (underfull benignos).
- Hardware de bancada definido; firmware e ponte **não implementados**.
- Produto: Waveshare ESP32-S3-LCD-1.28 (troca de 14/12), 603040 e puck Ø60×22; a 603450
  **não cabe** no puck.
- Pendências: espessura da placa Waveshare, R3/ISET, teste de RF, mockup de cartolina e medição da
  603040; recarga lenta (~8 h) aceita no MVP.

## Como compilar

```powershell
cd latex
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
```

Confira `Output written` no `.log`. `latexmk` não funciona aqui (falta Perl).
Não compile durante etapas de preparação documental que proíbam a execução.

## Material arquivado

O handoff antigo e os datasheets de alternativas descartadas estão em
[`archive/2026-12-12-limpeza/`](../archive/2026-12-12-limpeza/README.md). Esse
material não é fonte atual do projeto.
