# Hardware

Referências físicas do DeskMind, separadas por tipo de peça.

## Decisões e mecânica

- [`DECISOES.md`](DECISOES.md) — tela, placa, bateria, carga, puck e gates.
- [`mecanica/DIMENSOES.md`](mecanica/DIMENSOES.md) — fonte única das cotas do
  modelo 3D, com tipo de fonte (`oficial`, `medido`, `estimado` ou `projeto`).
- [`mecanica/BRIEFING-3D.md`](mecanica/BRIEFING-3D.md) — contrato do modelo 3D
  para o Claude/Blender.
- [`esquema/ESQUEMA.md`](esquema/ESQUEMA.md) — árvore de energia, pin map,
  proteções, conectores e gates elétricos.

Regra: datasheet de controlador/CI não define módulo/breakout; nesses casos, usar
desenho do fabricante do módulo ou medição. JPEG não é fonte de escala.

## `datasheets/`

10 PDFs ativos de componentes, organizados por grupo:

```text
datasheets/
├── placas/          MCUs e módulos
├── telas/           displays
├── microfones/      captura de áudio
├── amplificadores/  saída de áudio
├── carregadores/    carga e power-path
├── baterias/        células e packs
└── LEIA-ME.md       índice com uso e links
```

Mais 10 datasheets de alternativas descartadas estão em
`archive/2026-12-12-limpeza/datasheets/`. O índice completo, com o uso atual e os
links para cada PDF, está em
[`datasheets/LEIA-ME.md`](datasheets/LEIA-ME.md). Resumo da convenção:

- a **pasta** define o grupo (`telas/`, `baterias/` etc.);
- o **arquivo** é a peça em minúsculas (`gc9a01.pdf`, `ncr18650b.pdf`);
- o **uso** (bancada, produto ou alternativa) fica na tabela do índice.

## `modelo/`

Pranchas 2D de referência, separadas por assunto:

- `modelo/dock/modelo-dock.jpeg` — dock dobrável branco, 6 vistas, tela redonda.
- `modelo/avatar/robo-pixelado.jpeg` — 12 expressões do personagem (avatar da tela).

**Não há malha 3D** (`.blend`, `.glb`, `.stl`, `.step`) no repositório. As
dimensões em `docs/01 - Handoff 3D e Baterias.md` são estimativas visuais.

## Onde está a especificação

- BOM, alternativas e pinagem: `latex/secoes/04-hardware.tex`.
- Energia, mobilidade e dimensões: `latex/secoes/06-produto.tex`.
- Contexto e lacunas: `docs/01 - Handoff 3D e Baterias.md`.
