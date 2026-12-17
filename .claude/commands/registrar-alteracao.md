---
description: Registra no Obsidian o que mudou nesta sessão
---

Atualize o histórico obrigatório em `docs/04 - Registro de Alterações.md`.

Resumo informado pelo usuário, se houver: $ARGUMENTS

Procedimento:

1. Leia `docs/04 - Registro de Alterações.md` e preserve todas as entradas.
2. Descubra o que mudou nesta sessão:
   - se existir `.git`, rode `git status --short` e `git diff --stat`;
   - se não existir Git, liste apenas os arquivos que você realmente editou.
3. Adicione uma entrada nova **no topo** da seção “Registros”, com:
   - data ISO;
   - agente (`Claude Code`);
   - tarefa;
   - arquivos alterados;
   - verificação feita;
   - pendências.
4. Se nada foi alterado, registre “sem alterações” e o que foi auditado.
5. Não registre segredos, tokens, senhas, `.env` ou dados pessoais.
6. Não altere código nem outras notas nesta execução; só o registro.

No final, informe em uma linha o que foi registrado.
