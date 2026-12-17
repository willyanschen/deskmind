---
name: ui-ux-pro-max
description: Use ao montar ou revisar um sistema visual com os catálogos locais de estilos, paletas, tipografia, UX e gráficos incluídos nesta skill. Consulte as referências CSV pertinentes ao produto e à plataforma.
---

# UI/UX Pro Max — edição de referências locais

Esta edição usa os catálogos CSV locais incluídos em `references/`. Ela adapta o fluxo do projeto UI/UX Pro Max para consulta local das referências (lidas com as ferramentas de arquivo); não inclui nem depende dos scripts do repositório original. Consulte `LICENSE.txt` para a licença dos dados.

## 1. Reúna o contexto

Identifique o tipo de produto, público, tarefa principal, plataforma, marca, conteúdo, stack e restrições. Use os arquivos existentes para reconhecer padrões antes de propor uma nova direção. Se faltar um dado decisivo, faça uma pergunta curta ou declare a suposição que está usando.

## 2. Consulte apenas as referências relevantes

- `references/products.csv`: padrões por tipo de produto e recomendações de direção.
- `references/styles.csv`: estilos, situações em que funcionam e critérios de implementação.
- `references/colors.csv`: combinações de papéis de cor para tipos de produto.
- `references/typography.csv`: pares de fontes, clima e contextos adequados.
- `references/ux-guidelines.csv`: orientações práticas de navegação e interação.
- `references/app-interface.csv`: problemas comuns em interfaces de aplicativos.
- `references/charts.csv`: escolha, uso e acessibilidade de gráficos.

Leia as linhas relacionadas ao contexto, compare algumas opções e escolha uma direção coerente. Use os catálogos como referência, não como uma receita: explique em uma frase por que cada escolha serve ao produto. Não copie uma paleta ou estilo sem conferir contraste, legibilidade, marca e conteúdo.

## 3. Monte um sistema visual utilizável

Quando fizer sentido para o pedido, produza:

- uma direção visual curta e os princípios que a sustentam;
- papéis de cor com valores, estados e combinações de texto legíveis;
- fontes de título e corpo com hierarquia tipográfica;
- escala de espaçamento, formas e regras de superfície;
- estrutura da tela, componentes e estados de interação;
- comportamento responsivo, acessibilidade e movimento reduzido.

Use tokens semânticos em vez de espalhar valores sem função. Mantenha as decisões consistentes entre telas e temas. Escolha gráficos que correspondam à pergunta e aos dados; ofereça rótulos ou uma alternativa textual quando a leitura visual sozinha não bastar.

## 4. Revise antes de entregar

Confira hierarquia, contraste, tamanhos de toque, foco visível, teclado, rótulos, erros, estados vazios e adaptação a telas pequenas. Em um projeto existente, preserve a stack, os componentes e os padrões que já funcionam. Diferencie verificações realizadas de recomendações que ainda dependem de teste no navegador.

## Formato sugerido

1. Contexto e suposições.
2. Direção visual escolhida e motivo.
3. Tokens e estrutura principais.
4. Interações, responsividade e acessibilidade.
5. Implementação ou próximos passos pedidos.

## Fonte

Adaptado de [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill). Os CSVs selecionados são referências estáticas derivadas do repositório. O repositório declara licença MIT; veja `LICENSE.txt`.
