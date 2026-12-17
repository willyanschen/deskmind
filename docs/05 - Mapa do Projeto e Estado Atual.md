---
title: "DeskMind — Mapa do projeto e estado atual"
aliases:
  - Mapa do projeto
  - Estado atual
tags:
  - deskmind
  - indice
  - handoff
projeto: DeskMind
status: em-andamento
atualizado: 2026-12-16
---

# DeskMind — Mapa do projeto e estado atual

Nota de entrada para quem pega o projeto agora. Separa **o que está vigente** do que é **legado**, diz **onde parou** e o
que **espera uma resposta externa**. Cotas e decisões continuam nas fontes (`DIMENSOES.md`, `DECISOES.md`); aqui só há ponteiros.
Nada do que está abaixo foi impresso, gravado em placa ou comprado.

## 1. O produto em uma frase

Pet digital de mesa com **ESP32-S3** (puck Ø 60 mm) que mostra um robô animado numa tela redonda e serve de interface de
voz para o PC; a **ponte Python** (ainda não escrita) faz ASR, LLM, validação e ações. Uso pessoal, sem fins comerciais.

## 2. Estado em 2026-12-16

| Área | Estado | Observação |
|---|---|---|
| Pesquisa e planejamento (LaTeX) | Pronto (31 páginas, compilado em 14/12) | `latex/` |
| Escolha de hardware | Provisória e coerente | Waveshare ESP32-S3-LCD-1.28 (GC9A01A 240×240), ICS-43434, MAX98357A, puck Ø60 |
| **Bateria** | **Em espera** | Ver §3 |
| Modelo 3D | CAD e montagem da variante **T = 6,7 mm** prontos | Nada impresso. Pendências em §4 |
| Firmware (Rust, `esp-hal` 1.3) | **Compila**; nunca rodou em placa | Avatar em sprites, em camadas. Ver `src/firmware/README.md` (tem trechos antigos; ver §5) |
| Simulador no PC | Funciona | `src/simulador/` |
| Ponte Python | **Não iniciada** | `src/bridge/` vazio |
| Protótipo físico | Não existe | |

## 3. O que está esperando resposta (bateria)

- A 603040 de 800 mAh com PCM e fita **provavelmente não cabe** (diagonal ~60 mm contra ~56 mm internos; medida estimada por
  foto, não oficial).
- **Plano A:** pedir o desenho com medidas máximas a fabricantes/revendedores. **Mensagem enviada pelo usuário em
  2026-12-16**; nenhuma resposta ainda. Texto em `hardware/COMPRAS.md`, item 2. Critério de aceite: caber em
  6,3 × 31 × 41 mm incluindo PCM e fita.
- **Plano B:** PKCell LP503035 500 mAh, medidas oficiais MÁX 5,3 × 30,5 × 38,0 mm com PCM, carga máx. 250 mA (0,5 C).
  Exige baixar a carga da placa (R3 ≈ 820 kΩ, **estimativa** de ajuste de 3 pontos; medir a corrente real).
- Regra: **não fixar o CAD antes de medir e registrar a célula comprada** em `DIMENSOES.md`.

## 4. Pendências conhecidas

- Pino 1 físico de H1/H2 da Waveshare: **não verificado** (a fiação assume o lado do USB-C).
- Encapsulamento e layout do amplificador (MAX98357A): placa própria ainda por desenhar.
- Interferência residual: fio × fio 1 (0,05 mm); lasca de 0,9 mm³ na aba do LCD (entalhe mantido, decisão provisória).
- Só alguns renders foram abertos e conferidos visualmente.
- Teste de RF da antena e da espessura real da placa (roteiro em `docs/roteiro-teste-placa-rf.md`).
- Firmware: nunca testado em placa; taxa de quadros, cor/inversão do GC9A01 e porta USB-Serial-JTAG só se confirmam no hardware.
  Custo do render por sprites no ESP32 **não medido** (no PC: ~2 ms/quadro).
- Avatar: faltam o joinha (quadro 4) como sprite próprio, os braços dos quadros 5 e 6 em camadas, e a janela do simulador
  fechou sozinha uma vez (causa não achada).

## 5. Mapa das pastas

### Vigente (use)

| Caminho | O que é |
|---|---|
| `AGENTS.md`, `CLAUDE.md` | Regras permanentes para agentes de IA (o `CLAUDE.md` importa o `AGENTS.md`) |
| `docs/04 - Registro de Alterações.md` | Histórico **obrigatório** de toda sessão; o mais completo e o mais recente |
| `hardware/DECISOES.md` | Decisões de tela, placa, bateria, carga e gates |
| `hardware/COMPRAS.md` | Lista de compras e mensagem ao vendedor |
| `hardware/mecanica/DIMENSOES.md` | **Fonte única das cotas**, cada uma com fonte e grau de certeza |
| `hardware/esquema/` | `ESQUEMA.md` (energia, pin map), `LIGACOES.md` (ligações e estimativa de ISET) |
| `hardware/datasheets/` | PDFs por grupo + `LEIA-ME.md` |
| `hardware/mecanica/modelo3d/variante_T6.7/` | **Variante atual**: CAD, dock, montagem `deskmind_montagem-T6.7.blend`, renders |
| `hardware/mecanica/componentes_reais/` | Geometria das peças reais (STEP/STL oficiais e modelados), fotos de referência, texturas |
| `hardware/modelo/avatar/` | Pranchas de referência do robô e `sprites_ref4/` (fonte dos sprites do firmware) |
| `src/firmware/` | Firmware Rust; sprites em `assets/ref4/` |
| `src/simulador/` | Janela do PC com o mesmo código de avatar. Teclas: 1 idle, 2 ouvindo, 3 pensando, 4 entendi, 5 espera, 6 busca, 7 fala, 8 sucesso, 9 erro, V voz |
| `latex/` | Documento oficial (`deskmind-pesquisa-planejamento.tex` + PDF) |
| `.claude/skills/`, `.claude/commands/` | 12 skills (Blender, LaTeX, Python, documentação, pesquisa, escrita, QA, segurança, requisitos, diagramas) e o comando `/registrar-alteracao` |

### Legado (não use como fonte; mantido por histórico)

| Caminho | Por que é legado |
|---|---|
| `hardware/mecanica/modelo3d/` (raiz), `stl*`, `impressao*`, `step_T9.5`, `*_v05`, `*_v06`, `*T9.5*` | Variantes anteriores à T = 6,7 (T = 7,5 e T = 9,5). Medidas da placa eram proxy |
| `hardware/mecanica/layout-v01`, `mockup`, `PROJETO-CARCACA.md`, `PARAMETROS-CARCACA.md` | Propostas de carcaça v0.4; superadas pelo CAD paramétrico |
| `docs/alternativas-hardware.md`, `auditoria-hardware.md`, `01 - Handoff 3D e Baterias.md`, `03 - Auditoria e Skills.md` | Escritos antes da troca para a Waveshare (14/12) e do 3D T = 6,7; números podem estar velhos. Confirme no `DECISOES.md` |
| `archive/` | Material fora do fluxo; ver §6 |

Cuidado: o `README.md` do firmware descreve um robô **vetorial** (sem imagens). O código atual usa **sprites** extraídos de
`robo-pixelado-4.jpeg` (9 quadros 128×120, em camadas: corpo, cabeça, mãos, rosto, efeitos). Vale o código e o Registro.

## 6. Limpeza feita em 2026-12-16

- **Movidos, não apagados,** para `archive/2026-12-16-organizacao/` (mesmos caminhos relativos): 27 arquivos (6 `.blend1`,
  4 versões antigas de `componentes_v06`, 17 logs `verif*.log`). Para restaurar, mova de volta.
- **Apagados (a pedido do usuário):** `src/firmware/target/` (672 MB), `src/simulador/target_vis/` (66 MB) e o `target/` do simulador
  (recriado depois ao recompilar, 68 MB); os 36 sprites antigos `*_b/_n/_s/_t.bin` e o `MANIFEST.txt` de `src/firmware/assets/`
  (o código não os referencia); `m2.bin`, `m4.bin`, `m8.bin` de `assets/ref4/` (sobras); e os auxiliares do LaTeX
  (`.aux .log .out .toc .lof`, regeneram ao compilar; o PDF ficou). Total liberado: ~807 MB.
- **Conferido depois:** o simulador recompilou do zero sem erro e renderizou a folha completa (0,72 ms/quadro no PC).
  O firmware (ESP32) **não** foi recompilado depois da limpeza: o primeiro `cargo build` volta a baixar e compilar as dependências.
- **Renders antigos apagados (a pedido do usuário, depois de abrir uma amostra de cada geração):** os 47 PNG soltos de `modelo3d/` (v05 e T9.5 eram blocos cinza genéricos; os "real" e v06 mostram a carcaça T = 7,5; `render-topo` era um círculo cinza de teste) e as pastas `web/` e `web_render/` (visualizador de 14/12 com GLB de 5 MB e base64 de 6,8 MB). Todos regeneráveis pelos `.blend` e scripts. Ficam só os 9 renders da T = 6,7 em `variante_T6.7/`. Os componentes (`componentes_reais/`) **não foram abertos** um a um e ficam.
- **Segunda rodada (16/12):** apagados `hardware/modelo/avatar/sprites/` (14 PNG do avatar antigo) e seus geradores `prepare_sprites_v2.py` e `crop_sprites.py`, o `__pycache__`, o backup `avatar-preview.bak-20261215.html` e 8 renders `*-teste*.png` de `componentes_reais/` (nenhum documento os cita). Movidos para o arquivo os 3 `comp_*_v1_20261215.py` (versões antigas dos componentes).
- **Decisões que ficam com o usuário:** (a) _resolvido_: 12 das 24 skills (sem relação com o projeto) foram movidas para o arquivo e os textos corrigidos; (b) os 19 renders `-medio` de `componentes_reais/` (29 MB; alguns são citados nos documentos); (c) _resolvido_: apagados de `sprites_ref4/` os `cab?.npy`, `seg2.npy`, `q2_orig.bin`, `q4_orig.bin`, `mao_oculos.png` e `maos_meta.txt` (nenhum script os lê); ficam os `q*_orig.png`, `q*_corpo/_placa.png`, `maos2_meta.txt` e os `.bin` do firmware. Os scripts que geram os sprites (`extrai4c.py`, `maos2.py`, `sil.py`, `placas.py`) estão só na pasta temporária da sessão, **não no projeto**: se quiser reproduzir a extração, eles precisam ser guardados (ver pendência).
- **Mantido de propósito:** as variantes 3D antigas (v05, v06/T = 7,5 e T = 9,5): `.blend`, STEP, STL e scripts, que são o histórico das cotas.

## 7. Peso em disco

Repositório com ~0,6 GB depois da limpeza. O que pesa: `hardware/mecanica/modelo3d/` (~330 MB, das variantes e renders),
`hardware/mecanica/componentes_reais/` (~141 MB) e `hardware/datasheets/` (~79 MB). Os caches `target/` voltam a crescer
(~70 MB o do simulador; ~670 MB o do firmware) a cada build e podem ser apagados de novo sem perder fonte.

## 7b. Ferramentas do avatar (resolvido em 16/12)

Os scripts que geram os sprites agora estão no projeto, em `hardware/modelo/avatar/ferramentas/` (ordem de uso no `LEIA-ME.md`):
`extrai4c.py`, `maos2.py`, `placas.py`, `sil.py` e `atualiza_camadas.py`. Rodam dentro de `sprites_ref4/`. Verificado: a extração do
JPEG sai idêntica aos `q*_orig.png` e a regeneração reproduz os 31 `.bin` de `assets/ref4/` byte a byte. Os originais da extração
antiga (por média) ficam em `sprites_ref4/orig_media/` (o `maos2.py` os usa dentro da zona das mãos; não apague).

## 8. Como retomar

1. Leia `AGENTS.md` e os últimos itens de `docs/04 - Registro de Alterações.md`.
2. Confira se o vendedor respondeu a mensagem da bateria (§3); registre as medidas em `DIMENSOES.md` antes de mexer no CAD.
3. Scripts de build em `src/ferramentas/` (`compilar-simulador.cmd`, `compilar-firmware.cmd`). Simulador: `cargo build --release` em `src/simulador` (Windows: Visual Studio Build Tools; rodar pelo `vcvars64`).
   Modos sem janela: `--folha`, `--anim`, `--trans`, `--skills`.
4. Firmware: `cargo build --release` em `src/firmware` com o toolchain `esp` (`espup`) e o GCC Xtensa no PATH.
5. Regras: não inventar medida, preço ou fonte; JPEG não é escala; Git criado em 16/12 (push só com pedido do usuário; datasheets de terceiros estão no repositório: prefira repositório privado); registrar toda sessão.
