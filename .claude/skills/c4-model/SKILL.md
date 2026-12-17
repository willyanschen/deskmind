---
name: c4-model
description: Cria, explica ou revisa diagramas C4 de software a partir do material fornecido pelo usuário. Use para planejar arquitetura, documentar um projeto anexado ou atualizar um diagrama. Priorize Contexto e Contêiner; entregue Mermaid com decisões e suposições claras.
---

# C4 Model para opencode

Use o modelo C4 para explicar os limites e as partes de um sistema de software. Comece por Contexto e Contêiner. Acrescente Componentes ou Código quando forem pedidos ou ajudarem a responder uma questão específica.

## Contexto disponível

Baseie o diagrama nas informações fornecidas e nos arquivos que você puder ler. No opencode você tem acesso a arquivos e repositórios locais por caminho (read/glob/grep) quando tiver permissão; explore o projeto antes de desenhar. Se algo depender de arquivos inacessíveis, peça ao usuário que envie o conteúdo. Marque fatos, inferências e perguntas em aberto separadamente.

## Escolha do fluxo

- **Desenhar:** identifique o objetivo, usuários, sistema, integrações e restrições. Faça perguntas curtas quando uma resposta mudar o desenho; registre como hipótese o que ainda não foi confirmado.
- **Documentar material existente:** resuma apenas o código e os documentos fornecidos. Não diga que examinou um repositório quando só recebeu o caminho.
- **Revisar:** confira limites do sistema, usuários, sistemas externos, responsabilidades dos contêineres e relações descritas com verbos específicos.
- **Atualizar:** preserve os elementos válidos e explique o que mudou e por quê.

## Regras do diagrama

- O diagrama de Contexto mostra o sistema, os usuários e os sistemas externos relevantes.
- O diagrama de Contêiner mostra aplicações, serviços, armazenamento e suas responsabilidades. Nomeie tecnologias somente quando estiverem confirmadas.
- Cada relação deve ter uma direção e uma intenção compreensível, como “envia pedidos para” ou “lê o catálogo de”.
- Use Componentes para explicar a estrutura interna de um contêiner específico. Use diagramas de Código apenas quando uma pergunta de implementação exigir esse nível.
- Não invente integrações, tecnologias, dados ou limites. Identifique itens desconhecidos no diagrama ou nas notas.

## Entrega

Por padrão, mostre a resposta nesta conversa: uma breve síntese, blocos de código Mermaid para os níveis necessários e uma lista curta de suposições e decisões pendentes. Se o usuário pedir um arquivo, você pode criá-lo com a ferramenta de escrita; nunca afirme que salvou sem realmente ter escrito.

## Referências desta skill

Consulte, conforme necessário, `mermaid-c4-syntax.md` para a sintaxe, `level-template.md` para a estrutura de documentação, `review-checklist.md` para revisão e `supporting-diagrams.md` para Landscape, Deployment ou Dynamic. Exemplos ficam em `examples/`.
