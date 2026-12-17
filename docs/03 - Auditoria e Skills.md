---
title: "DeskMind — Auditoria e Skills"
aliases:
  - Auditoria DeskMind
  - Inventário de Skills
  - Guia Claude Code
tags:
  - deskmind
  - auditoria
  - skills
  - agentes
projeto: DeskMind
status: concluido
atualizado: 2026-12-12
fontes:
  - auditoria local de 2026-12-12
  - documentação oficial do OpenCode e do Claude Code
---

# DeskMind — Auditoria e Skills

> **Atualização 2026-12-14:** o puck Ø60×22 foi aprovado pelo usuário (D6) e o layout passou
> para a v0.2 (som lateral, cotas de datasheet/STEP/varejo). Onde este texto citar Ø58×20,
> interno 53 mm ou layout v0.1, vale `hardware/mecanica/PROJETO-CARCACA.md` e `DIMENSOES.md`.
> O corpo abaixo é o registro da análise original e não foi reescrito.

> [!info] Escopo desta nota
> **Nota de 2026-12-16:** das 24 Skills inventariadas abaixo, 12 sem relação com o projeto foram movidas para `archive/2026-12-16-organizacao/.claude/skills/` (backend-api-database, color-palette-and-maps, data-visualization, desenvolvimento-software, emil-design-eng, frontend-design, frontend-web-application, git-project-workflow, html-css-accessibility, impeccable, javascript-development, ui-ux-pro-max). O inventário abaixo é histórico.
>
> Registra a reconciliação documental de 2026-12-12, o inventário das 24 Skills,
> a configuração dos agentes e o guia curto para iniciar o Claude Code. Não
> implementa firmware, ponte, automações, personagem ou malha 3D.

## 1. Diagnóstico consolidado

| Área | Situação encontrada | Situação após esta revisão |
|---|---|---|
| D0 / D4 | Fase B listava BQ24074; D5 somava “carregador 3 mm” | XIAO com carga integrada no MVP; BQ24074 arquivado; carregador não ocupa módulo extra |
| Relatório | Status `concluido`, BOM e autonomia só de bancada | Status `em-revisao`; nota separando bancada × produto; RF-03/RF-11/RNF e energia qualificados |
| `docs/01` | `atualizado` duplicado; 603450 tratada como “Opção 1” geral; tarefas antigas | Frontmatter corrigido; 603450 restrita à bancada; tarefas e pendências atualizadas |
| LaTeX | Resumo, requisitos, energia, diagrama e concept art misturavam bancada e produto | Fontes revisadas para separar os dois cenários; **compiladas em 12/12: 31 páginas, 0 erros e 0 overfull**; Figuras 1 e 2 recompostas |
| README | Já distinguia 603040/603450, mas apontava `skills/` | Atualizado para `.claude/skills/`, docs/03 e estado do LaTeX |
| Skills | 24 pastas em `skills/`, caminho não descoberto automaticamente | Movidas para `.claude/skills/`; 24 nomes únicos; 7 textos genéricos adaptados |
| Agentes | `AGENTS.md` e `CLAUDE.md` duplicavam arquitetura; CLAUDE tinha puck Ø55 | `CLAUDE.md` curto, importa `AGENTS.md`; `AGENTS.md` é a fonte permanente |
| Configuração | Sem `opencode.json`, `.opencode/`, `.claude/`, MCP, hooks ou subagentes | Nenhum MCP/hook/subagente criado; só a fonte de Skills e o guia |
| Git | Sem `.git` | Não inicializado; nenhuma promessa de histórico |

### Conflitos resolvidos

1. **D0 × D4:** D0 Fase B passou a citar o carregador da XIAO; a opção BQ24074 foi
   preservada como alternativa histórica arquivada.
2. **D5 × D4:** removida a soma de “carregador 3 mm” da pilha do puck.
3. **Bancada × produto:** relatório, LaTeX, README e handoff agora dizem
   explicitamente qual hardware cada BOM/autonomia descreve.
4. **Skills:** a fonte física única passou a ser `.claude/skills/`, reconhecida
   pelo Claude Code e pela compatibilidade do OpenCode.
5. **Geometria:** referências antigas ao puck de Ø55 foram corrigidas para
   Ø58 externo / ~53 interno (D6), mantendo a prancha como estimativa histórica.

## 2. Arquivos alterados ou criados

| Caminho | Mudança |
|---|---|
| `README.md` | Estado, caminho das Skills, docs/03 e orientação aos agentes |
| `AGENTS.md` | Mapa para `.claude/skills/`, docs/03, BOM de bancada × produto, compilação condicionada |
| `CLAUDE.md` | Reescrito curto; importa `AGENTS.md`; guia de Skills e primeiro fluxo |
| `docs/00 - Início.md` | Data, docs/03, contexto de Skills e status do PDF |
| `docs/01 - Handoff 3D e Baterias.md` | YAML duplicado, bateria, puck, tarefas e pendências |
| `archive/2026-12-12-limpeza/docs/02 - Handoff de pesquisa para OpenCode.md` | Handoff histórico arquivado; saiu do fluxo ativo |
| `docs/03 - Auditoria e Skills.md` | **Novo:** este relatório, inventário e guia |
| `docs/04 - Registro de Alterações.md` | **Novo:** histórico obrigatório de mudanças de qualquer agente |
| `.claude/commands/registrar-alteracao.md` | **Novo:** comando `/registrar-alteracao` do Claude Code |
| `archive/2026-12-12-limpeza/README.md` | Índice do material histórico e motivo do arquivamento |
| `hardware/datasheets/LEIA-ME.md` | Índice atualizado para 10 PDFs ativos e 10 alternativas arquivadas |
| `docs/RELATORIO-PESQUISA.md` | Bancada × produto, RF/RNF, BOM, energia, dimensões e briefings |
| `hardware/DECISOES.md` | D0, D5, D3 e data de revisão |
| `latex/secoes/01-fundamentos.tex` | Resumo com os dois hardwares e autonomias |
| `latex/secoes/02-requisitos.tex` | RF-03, RF-11, RNF-04/05/06 |
| `latex/secoes/04-hardware.tex` | BOM de bancada, D4 e puck Ø58 |
| `latex/secoes/06-produto.tex` | Energia, autonomia, concept art, orçamento e gate |
| `latex/diagramas/arquitetura.tex` | Nós do dispositivo com bancada e produto |
| `.obsidian/app.json` | Ignora `.claude/` em vez de `skills/` |
| `.claude/skills/` | 24 Skills movidas de `skills/` |
| `.claude/skills/backend-api-database/SKILL.md` | Exemplo “Muse” generalizado |
| `.claude/skills/frontend-web-application/SKILL.md` | Exemplo “Muse” generalizado |
| `.claude/skills/data-visualization/SKILL.md` | Métricas de afiliados trocadas por métricas do DeskMind |
| `.claude/skills/escrita-e-revisao/SKILL.md` | Removida dependência de skill de afiliados |
| `.claude/skills/pesquisa-documental/SKILL.md` | Removida referência a TikTok Shop |
| `.claude/skills/quality-assurance/SKILL.md` | Vídeos/campanha trocados por voz/automação |
| `.claude/skills/mvp-requirements-architecture/SKILL.md` | Processo reescrito para o DeskMind |

## 3. Inventário das 24 Skills

Todas estão no formato de diretório `SKILL.md`, com `name` e `description`.
A procedência não é uniforme: `c4-model`, `emil-design-eng`, `frontend-design`,
`impeccable` e `ui-ux-pro-max` têm licença; algumas têm `ORIGEM.md`/`SOURCE.md`.
As demais não registram origem e **não devem ser redistribuídas** antes dessa
verificação.

| Skill | Uso no DeskMind | Decisão |
|---|---|---|
| `backend-api-database` | Persistência futura da ponte/configuração | Manter; adaptar quando houver banco |
| `blender-3d-modeling` | Puck/dock e malha futura | Manter para a fase 3D |
| `blender-materials-textures` | PBR/UV do puck | Manter para a fase 3D |
| `c4-model` | Diagramas C4 da ponte | Manter; usar no planejamento |
| `color-palette-and-maps` | Paleta de UI/estados | Manter para UI futura |
| `data-visualization` | Métricas de latência/consumo | Manter; adaptada |
| `desenvolvimento-software` | Planejamento e revisão de mudanças | Manter; uso imediato |
| `diagramas-mermaid` | Fluxos e arquitetura em Markdown | Manter; uso imediato |
| `documentacao-tecnica` | README, guias e especificações | Manter; uso imediato |
| `emil-design-eng` | Microinterações da UI futura | Manter para UI |
| `escrita-e-revisao` | Relatório e propostas | Manter; adaptada |
| `frontend-design` | Direção visual de UI nova | Manter para UI |
| `frontend-web-application` | Painel/configuração futura | Manter; adaptada |
| `git-project-workflow` | Versionamento futuro | Manter; não usar até haver Git |
| `html-css-accessibility` | Página/painel futuro | Manter para UI |
| `impeccable` | Revisão de UI existente | Manter para UI |
| `javascript-development` | Painel web futuro | Manter para UI |
| `latex-documentos` | Documento oficial | Manter; uso imediato |
| `mvp-requirements-architecture` | Requisitos do MVP | Manter; adaptada |
| `pesquisa-documental` | Fontes e checagem | Manter; adaptada |
| `python-development` | Ponte Python futura | Manter; não implementar agora |
| `quality-assurance` | Critérios de aceitação | Manter; adaptada |
| `secure-development` | Revisão de segurança/segredos | Manter; uso imediato |
| `ui-ux-pro-max` | Catálogo visual/UX | Manter para UI |

### Sobreposições

O cluster de UI (`frontend-design`, `frontend-web-application`,
`html-css-accessibility`, `impeccable`, `emil-design-eng`, `ui-ux-pro-max`) foi
inspecionado e **não consolidado agora**: não há interface de produto para
validar a sobreposição, e os papéis são distintos (direção, implementação,
acessibilidade, revisão e catálogo). Reavaliar quando a ponte tiver uma UI real.

## 4. Configuração de OpenCode e Claude Code

- **Fonte única:** `.claude/skills/<id>/SKILL.md`.
- **Claude Code:** descobre Skills de projeto em `.claude/skills/`; o guia de
  Skills recomenda essa pasta e `SKILL.md` com frontmatter.
- **OpenCode:** descobre `.claude/skills` por compatibilidade, além de
  `.opencode/skills` e `.agents/skills`. A precedência é por ID; não há IDs
  duplicados.
- **Instruções:** OpenCode lê `AGENTS.md`; `CLAUDE.md` é fallback quando não há
  `AGENTS.md`. Como ambos existem, o `CLAUDE.md` agora **importa** `AGENTS.md`
  com `@AGENTS.md`, evitando duas cópias da arquitetura.
- **Sem `opencode.json`:** não foi necessário; não há MCP, permissões
  customizadas ou fontes extras de Skills.
- **Sem `.mcp.json`, hooks ou `.claude/agents/`:** adiados por não haver
  necessidade concreta nesta fase de documentação.
- **Segredos:** nenhum token, chave ou `.env` foi criado ou lido.

### Nota de IA: Wi-Fi e Muse

- **Wi-Fi:** é o transporte do DeskMind. O ESP32 fala com a ponte por WebSocket;
  USB-C não transporta dados no MVP.
- **Muse Charm / agente Muse:** produto comercial fechado. O agente não tem API
  pública para integração; o Charm é um dispositivo Meta com Wi-Fi/5G e conta
  Muse.
- **Muse Gadgets SDK:** open source Apache 2.0, com firmware ESP32 e SDK Linux,
  mas é um cliente do cloud da Meta, não um modelo local.
- **Modelos Muse:** Glimmer tem pesos abertos Apache 2.0; Spark Open usa a
  licença própria da Meta, com condições comerciais. Modelos hospedados são
  acessados pela Meta Model API.
- **Decisão para o DeskMind:** Muse é provedor externo opcional, não dependência
  do MVP e não substitui o Ollama. Exige internet, conta, custo e revisão de
  privacidade; a ponte continua sendo o ponto de integração.

Fontes: [Muse Charm](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/),
[Muse Gadgets SDK](https://github.com/facebookincubator/muse-gadget-sdk) e
[Meta Model API](https://dev.meta.ai/docs/overview). A distinção entre pesos
abertos e licença OSI foi conferida na cobertura técnica de 2026; não tratar
“pesos abertos” como “open source” sem ler a licença.

## 5. Fontes oficiais consultadas

Consulta em **2026-12-12**:

| Fonte | O que foi confirmado |
|---|---|
| [OpenCode — Skills](https://opencode.ai/docs/skills/) | Descoberta em `.opencode/skills`, `.claude/skills` e `.agents/skills`; `SKILL.md` aninhado; ID vem do caminho; frontmatter |
| [OpenCode — Instructions](https://opencode.ai/docs/instructions/) | `AGENTS.md` é a instrução persistente; `CLAUDE.md` é fallback; ordem de carregamento |
| [Claude Code — Skills](https://code.claude.com/docs/en/skills) | `.claude/skills/<nome>/SKILL.md`; `/skills`; frontmatter e invocação |
| [Claude Code — Memory](https://code.claude.com/docs/en/memory) | `CLAUDE.md` e `.claude/CLAUDE.md`; quando há `CLAUDE.md`, `AGENTS.md` não é lido por padrão; import `@AGENTS.md` |

As demais fontes técnicas citadas no handoff (MCP, hooks, subagentes, Ollama,
Whisper, Piper, pywinauto, Blender/glTF) foram mantidas como referência
histórica; não foram necessárias para esta configuração.

## 6. Validações executadas

- [x] 24 diretórios de Skill com `SKILL.md` e 24 `name` únicos.
- [x] `docs/00`, `docs/01`, `docs/03` e `RELATORIO` com frontmatter válido e sem
      chaves duplicadas; o `docs/02` arquivado manteve o frontmatter.
- [x] `.obsidian/app.json` válido como JSON.
- [x] Links relativos e wikilinks das notas revisadas apontam para arquivos/notas
      existentes.
- [x] Nenhuma referência a `skills/` como fonte ativa nas fontes canônicas;
      menções históricas no handoff arquivado e nesta nota são intencionais.
- [x] Nenhum puck de Ø55 como cota ativa; restam apenas menções históricas nesta
      nota e no handoff arquivado.
- [x] Nenhum segredo foi criado; o backup antigo foi removido após validação.
- [x] **LaTeX compilado em 2026-12-12:** 31 páginas, 0 erros e 0 overfull; restam
      apenas underfull benignos e o aviso de `babel` sobre `brazil` obsoleto.
- [x] **Figuras 1 e 2 auditadas em 2026-12-12:** caixas, rótulos e conexões
      reorganizados para eliminar sobreposição na página 9 (cabeçalho 8).
- [ ] **Não testado:** firmware, ponte, áudio, carga, autonomia e encaixe físico.

## 7. Pendências e riscos

| Pendência | Impacto | Próxima ação |
|---|---|---|
| Módulo GC9A01 redondo × quadrado | Pode não caber no vão de ~53 mm | Medir o módulo comprado antes do mockup |
| 603040 sem datasheet | Medida e folga incertas | Paquímetro + previsão de inchaço |
| Orçamento de GPIO da XIAO | I2S + SPI + botões podem faltar | Fechar mapa antes do firmware |
| Mockup do puck | Altura/encaixe não validados | Papelão Ø58×20 com peças em escala |
| BOM própria do produto | Preços e disponibilidade voláteis | Cotação datada antes de comprar |
| Skills sem procedência uniforme | Risco de redistribuição | Registrar origem/licença antes de compartilhar |
| Sem Git | Sem diff/histórico | Decidir versionamento em etapa própria |

## 8. Guia rápido do Claude Code

1. Abra o terminal na raiz:
   `C:\Users\supor\Documents\Projetos\ESP32 DeskMind`.
2. Inicie com `claude`.
3. Confira as instruções com `/memory` e `/context all`; confira as Skills com
   `/skills`.
4. Leia, nesta ordem: `AGENTS.md`, `docs/00 - Início.md`,
   `docs/04 - Registro de Alterações.md`, `docs/01 - Handoff 3D e Baterias.md`,
   `docs/03 - Auditoria e Skills.md`, `hardware/DECISOES.md` e o trecho relevante
   do LaTeX.
5. Primeiro pedido sugerido:
   > Leia as instruções e as fontes canônicas. Não implemente firmware, ponte,
   > automações ou 3D. Proponha um plano incremental para a próxima etapa,
   > separando fato, fonte oficial, estimativa e pendência.
6. Antes de encerrar qualquer alteração, rode `/registrar-alteracao` ou atualize
   `docs/04 - Registro de Alterações.md` manualmente.
7. Para revisar instruções conflitantes, use `/doctor prompt-audit` (quando
   disponível na versão instalada).
8. Não peça para ignorar confirmações, expor credenciais ou executar shell
   livre.

## 9. Limpeza e arquivo

- Backup `backups/2026-12-12-pre-reconciliacao/`: validado e removido; tinha 66
  arquivos de texto/configuração.
- `archive/2026-12-12-limpeza/docs/`: handoff antigo do OpenCode.
- `archive/2026-12-12-limpeza/datasheets/`: 10 PDFs de alternativas descartadas
  (BQ24074, IP5306, MCP73831, ST7735, SSD1306, MAX9814, SPH0641, PCM5102A,
  PAM8403 e PAM8302A).
- `hardware/datasheets/`: 10 PDFs ativos; o índice `LEIA-ME.md` foi atualizado.
- O `docs/02` saiu do índice de `docs/00`; continua acessível pelo arquivo.
- Nada foi apagado além do backup; as alternativas foram preservadas no arquivo.
