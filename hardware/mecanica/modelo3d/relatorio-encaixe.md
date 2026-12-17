# Relatório de encaixe — blockout v0.4 (T=7.5, anel=0.0)

- H = 22.0 mm; altura interna 19.0 mm. Camadas em Z: amp 2.0–5.0, bateria 5.5–12.0, placa+tela 12.5–20.0; folga até a face frontal 0.50.
- **Resultado do blockout (folgas ≥ 0,5 e sem interseção): APROVADO**
- Critério final do briefing (folga ≥ 1 mm em cota estimada): **NÃO atendido** em: nenhum.

| Verificação | Valor (mm) | OK |
|---|---|---|
| folga à parede: Placa_Waveshare_Ø36,5 | 9.75 | sim |
| folga à parede: Tela_GC9A01_Ø32,4 | 11.8 | sim |
| folga à parede: Placa_USB-C | 5.81 | sim |
| folga à parede: Bateria_603040 | 1.05 | sim |
| folga à parede: Amp_MAX98357A | 14.84 | sim |
| folga à parede: Speaker_SP-1511S-2 | 1.73 | sim |
| folga à parede: Botao_PTT_B3F | 1.18 | sim |
| folga à parede: Botao_Mute_B3F | 1.18 | sim |
| folga à parede: Mic_flex_ICS-43434 | 1.17 | sim |
| folga tela→face frontal interna (T=7.5, anel=0.0) | 0.5 | sim |

## Fonte e estado de cada sólido

| Sólido | Camada | Fonte | Estado |
|---|---|---|---|
| Placa_Waveshare_Ø36,5 | FRENTE | wiki Waveshare | oficial/varejo |
| Tela_GC9A01_Ø32,4 | FRENTE | wiki Waveshare (Ø); espessura 1,8 ESTIMADA | ESTIMADO |
| Placa_USB-C | FRENTE | wiki Waveshare (saliência ≈3,0) | oficial/varejo |
| Bateria_603040 | MEIO | varejo; inchaço 0,5 | ESTIMADO |
| Amp_MAX98357A | TRAS | Adafruit | oficial/varejo |
| Speaker_SP-1511S-2 | TODAS | DigiKey | ESTIMADO |
| Botao_PTT_B3F | TODAS | Omron | ESTIMADO |
| Botao_Mute_B3F | TODAS | Omron | ESTIMADO |
| Mic_flex_ICS-43434 | TODAS | TDK AN-000088 | ESTIMADO |
| Parafusos M2x4 (4) | tampa/bossas | projeto (insertos Ø3,6x3,0; furo Ø3,2) | projeto |
| Carcaca_corpo / tampa / anel | — | PARAMETROS-CARCACA | projeto |

## Verificação de imprimibilidade (regras simples, sem fatiador)

- Parede lateral 2.0 mm e tampas 1.5 mm ≥ 1,2 mm: ok para bico 0,4.
- Furo do mic Ø1,0 e grelha Ø1,2: abaixo do que o FDM faz com confiança; usar Ø1,2+ ou furar depois.
- Bossas Ø5,5 com furo Ø3,2: parede de 1,15 mm, no limite.
- Orientação sugerida: corpo com a face frontal na mesa; tampa e anel com a face plana na mesa. **Não fatiado.**
- Guias da bateria: **não modeladas**; os cantos (r > 26) não cabem; usar calços de espuma de 1 mm.

Limites: caixas alinhadas aos eixos (a placa circular é tratada pelo raio); o furo USB-C usa 4,5 mm de altura e posição em Z **estimados (TBD)**; STEP não é gerado pelo Blender.
Cotas: `PARAMETROS-CARCACA.md`. Estimadas: T, espessura do mic em flex, posição da antena cerâmica.