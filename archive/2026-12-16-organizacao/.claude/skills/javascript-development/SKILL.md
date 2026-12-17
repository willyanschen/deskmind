---
name: javascript-development
description: Escreve, explica, revisa e depura JavaScript moderno para navegador ou Node.js. Use em tarefas de JavaScript, APIs, automação e interfaces web.
---

# Desenvolvimento JavaScript

Primeiro identifique o ambiente (browser, Node.js, ferramenta de build) e o código existente. Prefira sintaxe moderna e módulos ES quando compatíveis com o projeto. Use funções pequenas, nomes claros, validação de entrada e tratamento explícito de erros. Em operações assíncronas, use `async`/`await` com tratamento de rejeições e estados de carregamento/erro.

Evite dependências novas se a plataforma já oferece a função necessária. Não misture código de navegador com APIs exclusivas do Node. Para chamadas HTTP, trate status, timeout, resposta inválida e falha de rede; valide dados externos antes de usá-los. Nunca inclua tokens, senhas ou chaves no código.

Ao corrigir código, explique a causa, mostre a alteração mínima e indique como verificar. Preserve interfaces e comportamentos existentes, salvo pedido explícito para mudá-los. Separe fatos confirmados de suposições sobre arquivos ou dependências que não foram fornecidos.
