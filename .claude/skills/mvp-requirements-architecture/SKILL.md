---
name: mvp-requirements-architecture
description: Converte uma ideia de produto em requisitos, escopo MVP, fluxos, modelo de dados, integrações e plano de implementação com decisões explícitas. Use para amadurecer o projeto antes de pedir código ao opencode.
---

# Requisitos e arquitetura do MVP

## Objetivo
Transformar o contexto do DeskMind em plano que uma pessoa possa estudar e aprovar antes de implementar. Nesta fase, não escreva código, não instale dependências, não crie contas nem presuma que integrações ou permissões existem.

## Processo
1. Resuma objetivo, usuário, problemas e sucesso mensurável.
2. Separe decisões já tomadas, hipóteses, restrições e perguntas em aberto.
3. Desenhe o ciclo voz → ASR → intenção → validação → confirmação → ação → resposta → estado na tela.
4. Defina MVP e itens explicitamente fora de escopo; priorize teste online e bancada antes do produto físico.
5. Especifique requisitos funcionais e não funcionais, dados e proveniência, papéis/estados, erros/reexecução e riscos.
6. Liste integrações necessárias e, para cada uma, dados necessários, fonte oficial, elegibilidade, permissões e alternativa manual.
7. Proponha arquitetura simples, módulos, storage, banco, limites de segurança e decisões com trade-offs.
8. Gere diagramas C4 de contexto e containers, fluxo de operação e ERD se houver informação suficiente. Marque suposições no diagrama.
9. Crie roadmap em etapas com critério de conclusão e evidência de que funciona. Não trate estimativas de prazo como garantias.

## Entregáveis
PRD curto; mapa de decisões; fluxo; requisitos; modelo de dados inicial; arquitetura e diagramas; riscos/pendências; plano de implementação por etapas; checklist de prontidão para a implementação.

## Critério de prontidão
Só recomendar início do código quando objetivo, MVP, acesso às fontes de dados, processo de aprovação, custo aceitável e critérios de qualidade estiverem definidos ou marcados como hipóteses explícitas.
