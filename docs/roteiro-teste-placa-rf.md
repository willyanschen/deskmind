---
title: "DeskMind — Roteiro de teste da placa Waveshare (RF, carga, pinos)"
aliases:
  - Roteiro de teste da placa
tags:
  - deskmind
  - hardware
  - teste
projeto: DeskMind
status: pronto para usar quando a placa chegar
atualizado: 2026-12-14
---

# Roteiro de teste — Waveshare ESP32-S3-LCD-1.28

Para executar **quando a placa chegar**. Ordem pensada para descobrir primeiro o que muda o desenho
([[PARAMETROS-CARCACA]] §2). Nada aqui exige firmware novo: usar os exemplos da própria Waveshare
(`docs.waveshare.com/ESP32-S3-LCD-1.28`). **Não** escrevemos firmware neste projeto nesta fase.
Critérios com "(estimativa)" são meus, sem fonte; ajuste se houver referência melhor.

## 0. Antes de ligar (sem bateria)

1. Conferir o que veio: SKU 26541, 1,28" sem touch, headers 1,27 mm soldados ou não.
2. **Medir a espessura total** com paquímetro, em 3 pontos (centro, perto do USB-C, perto dos headers),
   com e sem os headers se der. Anotar `T` e o ponto mais alto. **Esta medida decide o anel espaçador:**
   T ≤ 7,5 → anel 0 · ≤ 9,5 → 2 · ≤ 11,5 → 4 · acima → rever (v0.3 ou CI do amp nu).
3. Medir o diâmetro (esperado 36,5), a saliência do USB-C (≈ 3,0 além do círculo) e a largura do conector (12,81).
4. Identificar visualmente a antena cerâmica na placa (foto) e **anotar a posição** (hoje suposta oposta ao USB-C).
5. Conferir no conector da bateria (MX1.25) qual é o pino 1 e se ele é VBAT (+), como no esquema (P1 pino 1 = VBAT).

## 1. Só USB, sem bateria

1. Ligar por USB-C com um medidor de corrente USB (se tiver) e rodar o exemplo de tela da Waveshare: tela acende, IMU responde.
2. Anotar o consumo com tela ligada e com Wi-Fi conectado (referência para a autonomia, não critério).
3. Confirmar que o BOOT/RESET funcionam e que a gravação pela USB faz o auto-reset sem apertar botão
   (o esquema tem o CH343P ligado a RESET/BOOT; **não testado**). Isso decide se a tampa precisa de furo.

## 2. Carga (só depois de conferir a polaridade)

**Riscos:** LiPo. Não carregar sem supervisão; célula com proteção (PCM); parar se esquentar ou inchar.

1. Com a 603040 de 800 mAh e o conector corrigido, **antes** de mudar o resistor medir a corrente de carga
   (esquema V1.1: R3 = 360 kΩ = 500 mA; revisão antiga: R3 = 160 kΩ = 1 A): **ler o R3 na placa** (lupa; marcação SMD "364" = 360 kΩ, "164" = 160 kΩ,
   se houver marcação) e medir a corrente. Se for 1 A, **não carregar a 603040 assim**: no máximo alguns segundos para medir.
2. Se a corrente for 500 mA (≈ 0,63 C), seguir se a etiqueta da bateria aceitar; se não, trocar o R3 por um valor maior e medir de novo
   (o valor exato exige o datasheet do ETA6096). Troca de resistor SMD exige solda fina.
3. Critério do projeto: temperatura da carcaça < 45 °C após 30 min de carga (`ESQUEMA.md` §8).
4. Verificar a leitura da bateria no GPIO1 com multímetro (esquema V1.1: R4 200 kΩ / R7 100 kΩ, fator 1:3; a revisão antiga tinha 100 kΩ/100 kΩ).

## 3. Teste de RF da antena cerâmica

Objetivo: saber se a placa com bateria e peças ao redor perde sinal a ponto de inviabilizar o puck.

Material: a placa, a 603040, um roteador/celular em hotspot fixo, fita, régua.
Medida: **RSSI** (dBm) do mesmo AP, lido pelo exemplo de Wi-Fi da Waveshare ou por um scan serial; 20 leituras por condição, anotar a média.

| # | Condição | O que muda |
|---|---|---|
| R0 | Placa solta, no ar, a 1 m do AP | referência |
| R1 | Bateria encostada na face dos componentes (como no puck) | efeito da bateria |
| R2 | R1 + amp (breakout) entre a placa e a bateria | efeito do amp |
| R3 | R2 dentro do mockup de cartolina do puck ([[folha-medicao-mockup]]) | efeito da carcaça |
| R4 | R3 com a placa girada 180° (antena para o outro lado) | posição da antena |
| R5 | R3 com o PTT apertado (mão perto da parede direita) | efeito do botão e da mão |

- **Critério de passagem (estimativa, sem fonte): queda de até 6 dB de R0 para R3.** Mais que isso: afastar
  a bateria da antena (deslocar em x) ou girar a placa antes de qualquer outra mudança.
- Repetir a 1 m, depois a 5 m com uma parede. Anotar chão/mesa de teste. Não usar mão perto da antena.
- Não é medição calibrada: serve para comparar condições entre si.

## 4. Pinos e periféricos (bancada, sem carcaça)

1. Conferir **fisicamente** os GPIO usados (`ESQUEMA.md` §3): 4, 5, 13, 14, 15, 16, 17 existem nos headers e estão livres.
2. Montar mic (flex ou breakout) e amp em protoboard e rodar um exemplo I2S da Waveshare/Espressif **sem escrever firmware novo**.
3. Registrar o que não funcionou e por quê; a decisão de pinos só fecha depois.

## 5. O que registrar e onde

| Resultado | Onde atualizar |
|---|---|
| `T`, posição da antena | [[PARAMETROS-CARCACA]] §2 e `modelo3d/blockout_v04.py -- T A` |
| Corrente de carga e R3 | `hardware/esquema/ESQUEMA.md` §2, DECISOES D4 |
| RSSI R0–R4 | nova tabela neste arquivo e [[PROJETO-CARCACA]] §3.3 |
| Mapa de GPIO confirmado | `ESQUEMA.md` §3 |
| Sempre | `docs/04 - Registro de Alterações.md` |

## 6. Não fazer

- Não carregar a 1 A a 603040.
- Não ligar a bateria sem conferir a polaridade do MX1.25.
- Não inventar resultado: se algo não for medido, ficar `TBD`.
