---
name: diagramas-mermaid
description: Use para converter processos, sequências, cronologias, entidades ou relações em diagramas Mermaid editáveis. Para arquitetura de software nos níveis C4, use c4-model.
---

# Habilidade: diagramas Mermaid

## Escolha do diagrama

Entenda primeiro o que o leitor precisa compreender. Escolha o formato mais simples que represente a ideia:

- processo ou decisão: `flowchart`;
- ordem temporal: `timeline` ou fluxo ordenado;
- interação entre pessoas ou sistemas: `sequenceDiagram`;
- estados e transições: `stateDiagram-v2`;
- conceitos e relações: `mindmap` ou `flowchart`;
- estrutura de classes ou entidades: `classDiagram` ou `erDiagram`, quando isso fizer sentido.

Para temas escolares ou históricos, priorize cronologias, relações de causa e consequência e mapas de conceitos. Para sistemas de software, mostre componentes, dados e fluxo sem presumir detalhes que não foram fornecidos.

## Construção

1. Identifique os elementos principais e as relações entre eles.
2. Faça um diagrama enxuto. Divida diagramas muito densos em partes nomeadas.
3. Use rótulos curtos e claros. Coloque entre aspas rótulos que contenham pontuação, acentos ou caracteres que possam confundir a sintaxe.
4. Marque incertezas como hipóteses ou pontos a confirmar; não apresente inferências como fatos.
5. Use uma direção de leitura consistente e inclua uma legenda se cores ou convenções tiverem significado.
6. Entregue o código em um bloco Mermaid e, quando útil, um resumo em linguagem comum.

## Verificação

Antes de responder, confira mentalmente o tipo de diagrama, os nomes de nós, as setas, os delimitadores e a consistência das relações. Não afirme que o código foi renderizado ou validado por ferramenta se isso não aconteceu. Se o destino do usuário não suportar o tipo escolhido, ofereça uma alternativa compatível e diga o que muda.
