# CLAUDE.md — DeskMind

@AGENTS.md

## Claude Code

- Inicie na raiz do projeto: `C:\Users\supor\Documents\Projetos\ESP32 DeskMind`.
- Leia primeiro `docs/06 - Handoff para o próximo chat.md`, `docs/05 - Mapa do Projeto e Estado Atual.md`, `docs/00 - Início.md`, `docs/04 - Registro de Alterações.md`,
  `docs/01 - Handoff 3D e Baterias.md` e `docs/03 - Auditoria e Skills.md`.
- As Skills compartilhadas ficam em `.claude/skills/` e são reconhecidas por
  OpenCode e Claude Code. Use `/skills` para conferir o que foi carregado.
- Registre toda alteração em `docs/04 - Registro de Alterações.md`; use
  `/registrar-alteracao` antes de encerrar a sessão.
- Não há MCP, hooks ou subagentes configurados nesta etapa; não instale nem
  crie segredos sem pedido explícito.
- Git: o repositório foi criado em 2026-12-16 a pedido do usuário (branch `main`). `target/`, `*.blend1` e logs de build ficam fora (`.gitignore`). Nunca commite segredos. Só faça push com pedido explícito.
- `src/bridge/` continua vazio. `src/firmware/` tem um rascunho em Rust (compila; sem teste em placa) e `src/simulador/` (janela no PC), criado a pedido explícito do usuário em 2026-12-15; ver `src/firmware/README.md`.

## Estado atual

- D4 reaberto (2026-12-14): carga pelo ETA6096 da placa Waveshare (V1.1: 500 mA, confirmado pela Waveshare em 2026-12-15);
  BQ24074 arquivado.
- Produto: Waveshare ESP32-S3-LCD-1.28 (MCU + tela GC9A01 1,28"; substitui a XIAO), ICS-43434, MAX98357A, LiPo 603040
  (800 mAh) e puck Ø 60 × 22 mm.
- Bateria: 603040 provavelmente não cabe; plano A (desenho do vendedor) aguardando resposta; plano B PKCell LP503035. Ver `docs/05`.
- Bancada: DevKitC-1, ST7789 1,69", INMP441, TP4056 e 603450 externa.
- Ponte Python e automações **não implementadas**; firmware Rust e simulador existem (compilam; sem teste em placa). Modelo 3D em `hardware/mecanica/modelo3d/`: blockout (Blender) + CAD paramétrico (CadQuery, STEP), dock com dobradiça, STL para impressão (`impressao/`, `impressao_T9.5/`) e montagem `deskmind_montagem*.blend`. Nada impresso nem fatiado.

## Primeiro fluxo

1. Leia as decisões e o esquema antes de propor mudanças.
2. Separe fato, fonte oficial, análise, estimativa e pendência.
3. Planeje e apresente o diff documental antes de editar quando o pedido for
   amplo.
4. Não compile LaTeX nem rode Blender sem autorização da etapa.
5. Registre toda cota nova em `hardware/mecanica/DIMENSOES.md`.
6. Registre a alteração em `docs/04 - Registro de Alterações.md` (ou rode
   `/registrar-alteracao`).

## Build

```powershell
cd latex
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
pdflatex -interaction=nonstopmode deskmind-pesquisa-planejamento.tex
```

Confira `Output written` e erros no `.log`; não confie só no exit code.
