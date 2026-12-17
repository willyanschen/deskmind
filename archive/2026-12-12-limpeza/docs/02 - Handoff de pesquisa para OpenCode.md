---
title: "DeskMind — Handoff de pesquisa para OpenCode"
aliases:
  - Handoff OpenCode DeskMind
tags:
  - deskmind
  - handoff
projeto: DeskMind
status: concluido
atualizado: 2026-12-12
---

# DeskMind — Handoff de pesquisa para OpenCode

> [!warning] Arquivado em 2026-12-12
> Documento histórico. Não é fonte atual; consulte `docs/03 - Auditoria e Skills`
> e as fontes canônicas em `docs/`.

> [!success] Executado em 2026-12-12
> O diagnóstico abaixo é um retrato **histórico** anterior à reconciliação. As
> divergências apontadas foram tratadas nesta data; o resultado, as Skills e o
> guia do Claude estão em [[03 - Auditoria e Skills]]. Não use este texto como
> estado atual sem conferir as fontes canônicas.

Este material reúne o diagnóstico observado no workspace, recomendações preliminares e um prompt pronto para orientar o OpenCode. Ele não substitui as fontes oficiais do projeto nem pede que o OpenCode comece a implementar o produto.

## Natureza das informações

- **Confirmado no workspace:** estado dos arquivos, decisões e referências encontrados em 12/12/2026.
- **Pesquisa externa:** comportamento documentado nas fontes oficiais ligadas ao final.
- **Análise:** conflitos, riscos e lacunas identificados ao comparar esses materiais.
- **Recomendação:** direção proposta para a próxima etapa, ainda sujeita à validação da equipe.
- **Não verificado:** desempenho, custos atuais, disponibilidade de peças, instalação de ferramentas e compatibilidade de cada modelo de IA.

# Diagnóstico verificado

## O que existe

- O projeto é um pet digital de mesa com ESP32-S3 e uma ponte Python no Windows. A ponte concentra reconhecimento de voz, LLM, validação das solicitações e ações no computador.
- O projeto está na fase de documentação e planejamento. As pastas src/firmware/ e src/bridge/ estão reservadas, mas ainda não contêm implementações do produto.
- As referências visuais originais são hardware/modelo/dock/modelo-dock.jpeg e hardware/modelo/avatar/robo-pixelado.jpeg. A primeira mostra um conceito de suporte; a segunda é uma folha 2D de expressões para o avatar da tela. Não existe malha 3D .blend, .glb, .stl ou .step.
- As imagens servem para forma e estilo, não para escala. As dimensões do produto devem continuar vindo de hardware/mecanica/DIMENSOES.md, com fonte oficial ou medição.
- A documentação canônica já cobre boa parte da pesquisa: docs/RELATORIO-PESQUISA.md, hardware/DECISOES.md, hardware/esquema/ESQUEMA.md, hardware/mecanica/DIMENSOES.md, hardware/mecanica/BRIEFING-3D.md, docs/01 - Handoff 3D e Baterias.md e o documento LaTeX.
- Há 24 Skills em `.claude/skills/` (originalmente em `skills/`), entre elas pesquisa documental, arquitetura de MVP, documentação técnica, desenvolvimento de software, Python, Blender, UI/UX, segurança e QA.
- Nomes encontrados no inventário local: backend-api-database, blender-3d-modeling, blender-materials-textures, c4-model, color-palette-and-maps, data-visualization, desenvolvimento-software, diagramas-mermaid, documentacao-tecnica, emil-design-eng, escrita-e-revisao, frontend-design, frontend-web-application, git-project-workflow, html-css-accessibility, impeccable, javascript-development, latex-documentos, mvp-requirements-architecture, pesquisa-documental, python-development, quality-assurance, secure-development e ui-ux-pro-max. O inventário de compatibilidade, uso e procedência está em `docs/03 - Auditoria e Skills.md`.
- OpenCode, Claude Code, Python, Node.js, Ollama e Git estão no PATH deste computador. Blender não foi localizado no PATH; isso não prova que não esteja instalado em outro local. A presença dos executáveis não confirma que modelos, dependências, servidores ou credenciais estejam configurados.
- Não foi encontrado um diretório .git no projeto. Portanto, não existe histórico Git local verificável e não se deve afirmar que o projeto está versionado.

## Divergências que precisam ser reconciliadas

1. ~~README.md ainda apresenta a LiPo 603450 de 1200 mAh como bateria principal.~~ Corrigido: o README já distingue 603040 no produto e 603450 na bancada.
2. ~~hardware/DECISOES.md, em D0/Fase B, ainda lista um BQ24074 com power-path.~~ Corrigido: D0 agora usa o carregador integrado da XIAO e preserva o BQ24074 como opção histórica arquivada.
3. ~~docs/RELATORIO-PESQUISA.md descreve componentes e estimativas da bancada sem separar o produto.~~ Tratado com nota de revisão, BOM de bancada rotulada e especificação do produto compacto.
4. ~~A ordem dos próximos passos não é uniforme entre AGENTS, DECISOES, o relatório e D8.~~ Consolidado: revisão de esquema, mockup/encaixe e teste online antes de fabricar ou energizar.
5. ~~A pasta skills/ não é uma localização padrão de descoberta.~~ Resolvido: as 24 Skills foram movidas para `.claude/skills/`, fonte reconhecida por Claude Code e pela compatibilidade do OpenCode.
6. O pedido original enumera nove nomes de documentos em inglês, mas o projeto usa documentação em português e já tem fontes canônicas. Os nomes devem ser tratados como conteúdos a cobrir; criar cópias paralelas só se houver necessidade real e se os links forem mantidos.

# Direção técnica recomendada para a equipe avaliar

## Arquitetura do produto

Manter a separação já definida:

1. **Dispositivo ESP32-S3:** captura áudio, sinaliza estado, exibe o avatar e reproduz áudio. Não guarda chaves de API, não escolhe ferramentas e não executa comandos do sistema operacional.
2. **Ponte Python no PC:** recebe mensagens autenticadas, coordena o pipeline, valida esquemas, aplica política de autorização, chama provedores de IA e executa somente capacidades explicitamente registradas.
3. **Provedores substituíveis:** interfaces separadas para ASR, LLM e TTS. Ollama/local é o caminho de baixo custo e privacidade para o MVP previsto em D8; nuvem deve ser opt-in, indicada ao usuário e estimada por uso.
4. **Interface e visualização:** primeiro validar o avatar 2D e o fluxo de estados. Uma interface desktop/web com Three.js e personagem 3D pode ser uma etapa posterior, caso o workspace ainda não tenha um frontend e o desempenho/custo justifique essa camada.
5. **Memória:** começar com contexto temporário da conversa. Memória persistente deve ser opt-in, editável e apagável, com retenção definida; não armazenar áudio bruto por padrão.

O fluxo de uma solicitação deve ser observável e interrompível: entrada → transcrição → intenção estruturada → validação de schema e política → confirmação quando necessária → execução da capacidade aprovada → resposta falada/visual → log local mínimo. Conteúdo vindo de tela, web, arquivos ou ferramentas é dado não confiável; não pode ganhar autoridade para iniciar novas ações.

## Utilidade prática e ações no computador

A utilidade do assistente deve ser validada com ações concretas, não apenas conversa. O escopo inicial já citado em D8 — abrir aplicativos permitidos, criar arquivos em uma pasta sandbox, responder perguntas, pesquisar na web e controlar mídia/volume — pode ser usado para testes graduais.

Para a solicitação “abra o Claude e prepare um prompt sobre X”, tratar como uma capacidade específica, com campos tipados e limites claros:

- abrir somente um aplicativo cadastrado;
- compor o texto no DeskMind e mostrar a prévia ao usuário;
- preencher o campo de texto por UI Automation quando a integração for testada;
- exigir confirmação visível do usuário antes de enviar o conteúdo a um serviço externo;
- informar claramente o que será enviado e para qual aplicativo.

Não oferecer uma ferramenta genérica run_command, shell livre, PowerShell arbitrário, teclado/mouse irrestritos ou execução de texto produzido pelo modelo. Start-Process deve receber identificadores e caminhos previamente permitidos, não strings arbitrárias do LLM. Para automação de interface, avaliar primeiro controles de acessibilidade/UI Automation com pywinauto; a cobertura varia por aplicativo, então cada integração precisa de teste específico. Ações destrutivas, envio externo, compras, exclusão, alteração de configuração e elevação de privilégios exigem confirmação apropriada ou ficam fora do MVP.

## Voz e IA

- A documentação existente recomenda Whisper.cpp local para ASR e Piper via sherpa-onnx para TTS PT-BR. Manter como opções a avaliar, não como resultado de benchmark do nosso computador.
- D8 menciona Web Speech no navegador para teste online. Usar isso apenas com o fluxo de áudio e as implicações de privacidade explicitados; verificar suporte no navegador-alvo. Para o produto, comparar com ASR local.
- Ollama oferece tool calling para modelos compatíveis, mas o suporte precisa ser validado para a combinação exata de versão/modelo. Mesmo com tool calling, a decisão final e a validação ficam na ponte Python.
- Um adaptador de provedor evita atrelar toda a aplicação a um único LLM. Não fixar nomes, preços ou limites de modelos sem consulta oficial na data da escolha.
- Comparar qualidade PT-BR, latência medida, RAM/VRAM, custo de operação, privacidade, licença e esforço de instalação no PC que o grupo realmente usará.
- A saída do modelo deve usar JSON limitado a um catálogo de capacidades e validado com schema, tipos, limites, diretórios permitidos, estado de confirmação e política de timeout.

## Personagem, emoções e animação

A referência atual oferece doze expressões iniciais: neutro/idle, feliz, ouvindo, pensando, surpreso, triste/energia baixa, dormindo, confuso/erro, alerta, afetuoso, trabalhando e acenando. Preservar o desenho do avatar: corpo branco estilizado, visor escuro, olhos ciano/azuis e expressões simples.

Separar três conceitos:

- **Estado do assistente:** idle, listening, thinking, responding, executing, awaiting_confirmation, completed, error e sleeping.
- **Pista emocional:** neutral, happy, curious, surprised, confused, sleepy, excited, concerned, affectionate e determined.
- **Apresentação:** expressão dos olhos, gesto, pose, animação idle e transição.

No MVP, escolher estados e reações por eventos e regras determinísticas: o estado operacional tem prioridade; emoções são camadas limitadas por intensidade/duração; transições têm prioridade e cancelamento; erro e confirmação nunca são mascarados por alegria. Não sortear emoções aleatoriamente. O LLM não pode alterar o estado de segurança nem autorizar ação; no máximo pode sugerir um rótulo de emoção de uma enumeração permitida, sujeito a regras.

Como a tela de produto documentada é redonda, 240×240 e ligada a um ESP32-S3, começar com olhos/expressões 2D leves e poucos gestos de estado no dispositivo. Isso valida legibilidade, personalidade e consumo antes de criar rig e animações 3D para o hardware. O 3D pode servir primeiro à interface do PC ou a renders conceituais; não presumir que Blender/Cycles rode no ESP32.

Se a etapa 3D for aprovada, usar Blender para modelar/rigar e exportar ações nomeadas em glTF/GLB. Three.js GLTFLoader e AnimationMixer são opções de reprodução no navegador. Draco, Meshopt e KTX2 são otimizações opcionais que exigem os respectivos decodificadores/loaders e medição no dispositivo-alvo. O GLB precisa passar por conferência de ações exportadas, materiais, tamanho, memória e taxa de quadros. Render offline (Cycles) é para imagens/vídeos, não a arquitetura da animação interativa.

## Skills, agentes, MCPs e ferramentas

As Skills existentes devem ser auditadas pelo conteúdo real antes de renomear ou substituir. Candidatas úteis já presentes: pesquisa-documental, mvp-requirements-architecture, documentacao-tecnica, desenvolvimento-software, python-development, secure-development, quality-assurance, blender-3d-modeling, blender-materials-textures, frontend-web-application, frontend-design, html-css-accessibility e diagramas-mermaid. Candidatas de sobreposição a comparar: frontend-design, frontend-web-application, ui-ux-pro-max e impeccable; além de escrita-e-revisao/documentacao-tecnica e as Skills gerais de Blender.

Não criar automaticamente doze Skills. Se uma lacuna permanecer depois da auditoria, priorizar poucas Skills acionáveis, como character-rigging-animation, threejs-character-runtime ou assistant-tool-safety; fundir ou ampliar instruções próximas quando isso evitar redundância. Skills devem orientar procedimentos reutilizáveis, não copiar o AGENTS.md inteiro. Uma Skill não é um subagente nem um MCP.

OpenCode e Claude Code têm formatos/configurações diferentes. Claude Code reconhece Skills de projeto em .claude/skills/<id>/SKILL.md; OpenCode também reconhece .claude/skills como local de compatibilidade. OpenCode ainda pode incluir outra pasta pelo campo skills de opencode.json[c]. Escolher uma única origem física e verificar IDs duplicados, frontmatter e carregamento em ambas as ferramentas. Não presumir que deixar as Skills em skills/ as torna visíveis ao Claude Code.

Subagentes devem ser poucos, com tarefa e permissões claras. Claude Code usa definições .claude/agents/*.md; OpenCode tem sua própria configuração de agentes. Não copiar um arquivo de agente de uma ferramenta para outra sem conversão e validação. Sugestões futuras: revisor de arquitetura/segurança somente leitura e especialista de personagem/asset pipeline, apenas quando as tarefas existirem.

Não é necessário instalar MCP para esta etapa: leitura local, terminal, navegador e Blender headless, se instalado, são suficientes. MCP é uma integração de ferramentas/contexto externa; não substitui Skill, agente ou API. Só adicionar um servidor MCP quando houver serviço concreto, origem verificada, permissões mínimas, tratamento de credenciais e valor que não exista numa ferramenta local. Nunca colocar segredo em arquivo versionado. Hooks do Claude Code executam comandos de shell automaticamente: introduzir só para verificações determinísticas de baixo risco, depois de revisar comandos, escopo e efeitos.

## Viabilidade econômica e divisão do MVP

Não há nesta auditoria cotação atual nem medição de desempenho do PC. O OpenCode deve atualizar preços de hardware e tarifas de APIs a partir de fonte direta, registrar data, loja/região e unidade, e separar custo inicial do custo mensal.

Para a equipe de estudantes, comparar três cenários, sem inventar valores:

- **Quase zero:** usar PC disponível, Ollama/local, Whisper.cpp/Piper locais, navegador para interface e protótipo só em texto/2D; comprar apenas peças imprescindíveis da bancada.
- **Intermediário:** bancada com os módulos já listados, áudio por push-to-talk e um LLM local ou pequena cota de API opcional.
- **Expandido:** protótipo compacto, personagem 3D na interface do PC e serviços em nuvem opcionais, com custo recorrente calculado.

Fórmulas mínimas: custo recorrente de nuvem = volume mensal de tokens/minutos × preço oficial vigente; custo local = consumo elétrico medido × tarifa local + armazenamento/peças necessárias. Apresentar itens comprados, já disponíveis, emprestados, opcionais e pendentes de cotação. Fazer a primeira demonstração sem compra adicional sempre que o PC existente permitir.

# Prompt final para enviar ao OpenCode
```text

Trabalhe no workspace C:\Users\supor\Documents\Projetos\ESP32 DeskMind. Leia este handoff inteiro e depois siga as instruções locais. Você é o integrador e organizador deste workspace; Codex preparou diagnóstico e recomendações, e Claude Code será o agente de desenvolvimento contínuo. Seu objetivo nesta etapa é reconciliar a documentação e preparar um ambiente claro e verificável para o Claude. **Não implemente o assistente, firmware, ponte Python, personagem, automações do Windows nem malhas 3D.**

## Regras de trabalho

1. Antes de editar, releia AGENTS.md, CLAUDE.md, README.md, docs/00 - Início.md, docs/01 - Handoff 3D e Baterias.md, docs/RELATORIO-PESQUISA.md, hardware/DECISOES.md, hardware/esquema/ESQUEMA.md, hardware/mecanica/DIMENSOES.md, hardware/mecanica/BRIEFING-3D.md, os trechos relevantes de latex/ e todas as Skills em skills/. Faça também uma varredura por .claude, .opencode, opencode.json, opencode.jsonc, .mcp.json, settings e instruções em subpastas. Não mostre valores de segredos ao reportar arquivos locais.
2. O projeto não tem .git. Não inicialize Git, não faça commit e não afirme ter histórico. Antes de mudanças relevantes, faça uma cópia datada somente dos arquivos de texto/configuração que pretende editar, fora das pastas grandes de datasheets e imagens. Registre os caminhos das cópias e evite criar duplicatas de arquivos de referência.
3. Faça primeiro um diagnóstico e uma lista de mudanças planejadas. Depois execute as mudanças documentais/configuracionais necessárias dentro do escopo abaixo. Preserve arquivos, decisões, hyperlinks e dados úteis. Não apague decisões históricas; registre revisão, motivo e status.
4. Consulte documentação oficial atual para qualquer configuração de OpenCode/Claude Code, Skill, agente, MCP, hook, formato de modelo ou ferramenta. Registre URL direta, título, data de consulta e o que foi confirmado. Não use snippets antigos como prova de que uma configuração ainda é válida.
5. Separe em toda documentação: fato confirmado no workspace, afirmação de fonte oficial, análise, recomendação, estimativa e pendência. Não invente preço, DOI, métrica, medição, ferramenta instalada ou resultado de teste.

## Fontes locais e limites do projeto

- O LaTeX e as notas existentes são as fontes canônicas; atualize-as em vez de criar cópias em paralelo.
- src/firmware/ e src/bridge/ continuam vazios por decisão de escopo. Não coloque código de exemplo neles.
- As imagens em hardware/modelo/ são referências 2D, não CAD, nem prova de dimensão. O avatar da prancha é uma expressão para tela, não a carcaça física.
- Toda dimensão mecânica deve continuar rastreável em hardware/mecanica/DIMENSOES.md, usando datasheet/desenho oficial ou medição. Se faltar dado, mantenha TBD e abra uma pendência; não estime escala pela imagem.
- Diferencie protótipo de bancada (DevKitC-1, ST7789, INMP441, TP4056 e 603450 externa) do produto compacto (XIAO ESP32S3, GC9A01, ICS-43434, MAX98357A, 603040, puck Ø58×20 mm).
- D4 determina carregador/power-path integrado da XIAO para o MVP; BQ24074 é alternativa arquivada. D0 ainda tem texto contraditório sobre isso. Corrija a documentação sem reescrever o histórico da decisão.
- Segurança: LLM propõe JSON; ponte valida; catálogo fechado de ações; nenhuma shell livre; chaves fora do ESP32 e de arquivos compartilháveis; confirmações proporcionais ao risco.

## Trabalho solicitado

**A. Auditoria do estado real**

- Gere uma tabela de arquivos existentes, conteúdo canônico, conteúdo duplicado/conflitante e situação (manter, corrigir, consolidar, pendente).
- Identifique toda divergência material entre README, AGENTS, CLAUDE, relatório, decisões, esquema, LaTeX e handoff 3D.
- Confirme o inventário das 24 Skills: nome, caminho, propósito, compatibilidade/formato, manutenção/procedência, duplicidade, pertinência imediata e se deve manter, combinar, adaptar ou deixar para fase futura.
- Verifique as ferramentas instaladas com comandos somente de identificação/versão. Não instale nada nem inicie serviços. Blender não foi localizado no PATH na auditoria inicial; confirme sem inferir que ele inexiste no computador.

**B. Reconciliação documental**

- Atualize README.md para não contradizer as decisões atuais de bateria, status do firmware/bridge e escopo.
- Revise D0 e textos ligados ao D4 para que a XIAO com carregador integrado apareça como decisão atual, sem apagar a opção histórica BQ24074.
- Marque claramente o que no relatório é BOM de bancada e o que é opção do produto compacto. Revalide links, valores, custos e alegações de desempenho que possam ter mudado.
- Consolide as fases e gates do roadmap. Antes de fabricação/energização física, mantenha revisão do esquema e proteções, mockup/encaixe, medição das peças e aprovação do teste online.
- Não crie nove arquivos só para atender aos nomes ingleses do pedido original. Cubra os conteúdos de PROJECT_AUDIT, TECHNICAL_RESEARCH, SYSTEM_ARCHITECTURE, CHARACTER_SPECIFICATION, EMOTION_SYSTEM, SKILLS_INVENTORY, MCP_AND_TOOLS, IMPLEMENTATION_ROADMAP e OPENCODE_HANDOFF atualizando as fontes canônicas. Crie uma nova nota em docs/ apenas quando um assunto importante não couber em nenhuma nota atual; use português, Obsidian frontmatter, links, ID/tags coerentes e atualize docs/00 - Início.md.

**C. Especificação técnica que deve ser refletida na documentação**

- Manter ESP32-S3 como cliente de baixo privilégio e ponte Python como local de políticas, provedores e execução.
- Definir interfaces separadas para ASR, LLM, TTS, capacidades, estado, memória e transporte; comparar opções por qualidade PT-BR, latência medida, custo, privacidade, dependências e compatibilidade.
- Tratar Ollama como opção local prevista em D8, não como modelo garantido. Confirmar tool calling no modelo e versão escolhidos. Nuvem deve ser opt-in, com conta, credenciais e custo descritos.
- Delimitar ações em capacidades como abrir app conhecido, criar arquivo dentro de sandbox, consultar informação e controlar mídia. Para “abrir Claude e preparar prompt”, compor/mostrar prévia, preencher somente integração testada, e pedir confirmação explícita antes de enviar o texto para fora do computador.
- Não criar run_command, shell livre, PowerShell livre ou ferramenta genérica de teclado/mouse. Aplicar schema, allowlist, caminho normalizado/confinado, timeout, cancelamento, log mínimo e confirmação por nível de risco.
- Especificar memória por etapas: contexto transitório no MVP; memória persistente futura somente opt-in, visível, corrigível e apagável; não gravar áudio bruto por padrão.
- Separar estado operacional, emoção e animação. Mapear as doze expressões fornecidas para eventos e definir prioridades, duração, intensidade, transições e cancelamento. Não permitir emoção aleatória nem que a IA sobreponha confirmação, erro ou estado de segurança.
- Priorizar avatar 2D leve na tela 240×240 do ESP32. Tratar rig/GLB/Three.js como alvo desktop/web futuro até haver medição de desempenho e necessidade validada. Se recomendado, documentar pipeline Blender → GLB → GLTFLoader/AnimationMixer e validar explicitamente as animações exportadas.
- Apresentar comparação econômica em cenários baixo, médio e expandido; precificar apenas após consulta datada a fonte oficial/loja aplicável. Separar gasto inicial, mensal, energia, peças já disponíveis e cotação pendente.

**D. Organização para OpenCode e Claude Code**

- Audite skills/ em vez de copiar tudo. O formato oficial de Claude Code é .claude/skills/<id>/SKILL.md; OpenCode reconhece .claude/skills por compatibilidade e também tem local .opencode/skills e a opção de adicionar fontes pelo campo skills da configuração. Escolha uma fonte canônica compartilhada depois de conferir a configuração real e evite IDs repetidos. Se mover a pasta, faça backup apenas dos arquivos que serão movidos e atualize todas as referências.
- Diferencie instruções permanentes (AGENTS.md/CLAUDE.md), Skills (procedimentos reutilizáveis), subagentes (especialistas com escopo/permissões) e MCPs (servidores de ferramentas/dados). Não repita o AGENTS inteiro nas Skills.
- Mantenha somente Skills acionáveis e úteis. Para sobreposições, prefira consolidar frontend-design, frontend-web-application, ui-ux-pro-max e impeccable depois de inspecionar seu conteúdo. Reuse pesquisa, arquitetura, documentação, segurança, QA, Python e Blender existentes. Só adicione instruções específicas de rigging/animação, personagem/emoção, integração de IA ou Three.js se a auditoria provar lacuna e se houver uma fase real que as use.
- Não instalar MCPs nesta preparação. Documente candidatos apenas se houver necessidade concreta, procedência e permissões. Configuração compartilhável não pode conter tokens; segredos devem ficar em arquivo local ignorado ou cofre documentado.
- Não crie numerosos subagentes/hooks por aparência. Se houver valor prático, comece com um agente de revisão somente leitura e outro especialista opcional; use formatos distintos e oficiais de cada ferramenta. Hooks são comandos shell automáticos: inclua apenas após revisão de comandos e efeitos.
- Forneça um guia curto de inicialização do Claude Code que diga em qual diretório iniciar, quais arquivos ler primeiro, como confirmar Skills (/skills ou comando oficial atual equivalente), como ver MCPs/agentes e como executar o primeiro fluxo de planejamento. Não exponha credenciais nem mande o Claude ignorar confirmações.

**E. Validação e entrega**

- Verifique links relativos e wikilinks alterados, YAML/frontmatter, referências a arquivos, ausência de caminhos impossíveis, status coerente e se a configuração é sintaticamente válida de acordo com o schema oficial.
- Não execute testes do produto, não compile firmware/LaTeX e não rode Blender como se o produto estivesse implementado. Faça apenas validação documental/configuracional de baixo risco e identifique tudo que dependa da equipe.
- Entregue um relatório final com: diagnóstico; arquivos alterados/criados; conflitos resolvidos; decisões não resolvidas; Skills mantidas/combinadas/criadas e motivo; configuração de OpenCode/Claude; MCPs/hooks/agentes adicionados ou conscientemente adiados; fontes consultadas; validações efetuadas; dependências/custos pendentes; comandos para iniciar Claude Code.
- Se uma mudança exigir decisão da equipe ou comprometer segurança, não a invente: registre alternativas, impacto e uma pergunta objetiva. Continue todo o trabalho documental independente.

## Critério de aceite

O workspace deve ficar sem contradições conhecidas sobre hardware/status, com uma fonte canônica por assunto, Skills localizáveis pelo OpenCode e Claude Code, nenhuma chave no workspace compartilhável, instruções curtas e não conflitantes, rastreabilidade de fontes/decisões e um roteiro que permita ao Claude começar por planejamento/avaliação incremental. Não começar a construir o assistente nesta etapa.

## Fontes oficiais consultadas em 12/12/2026

- [Claude Code — Skills](https://code.claude.com/docs/en/skills): locais padrão, estrutura SKILL.md e frontmatter.
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents): .claude/agents, ferramentas, permissões e Skills pré-carregadas.
- [Claude Code — MCP](https://code.claude.com/docs/en/mcp): escopos local/projeto/usuário, .mcp.json e consentimento.
- [Claude Code — Hooks](https://code.claude.com/docs/en/hooks-guide): hooks executam comandos de shell em eventos.
- [OpenCode — Skills](https://opencode.ai/docs/skills/): diretórios reconhecidos, fontes e IDs.
- [OpenCode — Instructions](https://opencode.ai/docs/instructions/): descoberta e combinação de AGENTS.md/CLAUDE.md.
- [Ollama — Tool support](https://ollama.com/blog/tool-support): suporte a chamadas de ferramenta depende do modelo.
- [Whisper.cpp — repositório oficial](https://github.com/ggml-org/whisper.cpp): inferência Whisper local; desempenho depende do hardware e build.
- [sherpa-onnx — Piper TTS](https://github.com/k2-fsa/sherpa/blob/master/docs/source/onnx/tts/piper.rst): execução de modelos Piper com sherpa-onnx.
- [pywinauto — Getting Started](https://pywinauto.readthedocs.io/en/latest/getting_started.html): escolha do backend UIA/Win32 segundo a aplicação.
- [Microsoft PowerShell — Start-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/start-process): referência e alerta de entrada não confiável.
- [Blender 5.2 LTS Manual — glTF 2.0](https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html): exportação de ações/animações e limites do formato.
- [Three.js — GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html) e [AnimationMixer](https://threejs.org/docs/pages/AnimationMixer.html): carregamento e reprodução de animações.
- [glTF Transform](https://gltf-transform.dev/): ferramentas de análise/otimização e extensões glTF.

Fontes e preços são temporais. Revalide os detalhes antes de fixar versões, tarifas, compatibilidades ou compras.
```
