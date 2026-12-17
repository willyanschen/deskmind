---
name: backend-api-database
description: Planeja APIs e persistência de dados para aplicações, incluindo esquema, validação, autenticação, erros e migrações. Use ao projetar backend, banco ou integração externa.
---

# Backend, APIs e banco de dados

Defina recursos, consumidores, operações, dados pessoais, permissões e requisitos de desempenho antes de escolher a implementação. Documente contrato da API, formatos de entrada/saída, erros esperados, paginação, limites e versão.

Modele dados com chaves e restrições explícitas. Para o DeskMind, se houver persistência, separe configuração, dispositivos, sessões, memória opt-in e registros de auditoria; cada métrica ou registro deve guardar origem e data. Use migrações versionadas e plano de reversão. Não armazene segredos nem tokens em tabelas de negócio.

Para integrações externas, prefira APIs oficiais e escopos mínimos. Trate timeout, rate limit, respostas inconsistentes, tentativas idempotentes e logs sem credenciais. Mantenha importação manual/CSV como alternativa se não houver acesso autorizado. Não alegue que uma API ou permissão existe sem verificar documentação atual.
