---
name: blender-materials-textures
description: Planeja materiais PBR, UVs e mapas de textura para Blender, jogos, render ou produto 3D. Use quando o pedido mencionar mapa de cor, textura, UV, normal map ou materiais.
---

# Materiais e mapas de textura

Confirme o destino e o renderizador, a escala, a resolução, o espaço de UV e o estilo visual. Diferencie os mapas e seus usos:

- Base Color/Albedo: cor sem iluminação embutida.
- Roughness: variação de brilho e aspereza; normalmente dado não colorimétrico.
- Metallic: regiões metálicas; não use como controle genérico de brilho.
- Normal: detalhe de orientação da superfície; confira formato/tangente e orientação correta.
- Height/Displacement: relevo geométrico aparente ou real.
- Ambient Occlusion: sombreamento de proximidade, com uso moderado.
- Opacity/Alpha: transparência quando o material e o destino suportarem.

Explique quais entradas são dados lineares e quais são imagens de cor sRGB; não trate mapas numéricos como imagens coloridas. Verifique escala consistente, seams, distorção UV, repetição e resolução. Não invente um mapa que não foi fornecido: descreva como criá-lo ou quais dados faltam. Ao entregar uma configuração, liste textura, canal, espaço de cor, conexão do shader e formato de exportação.
