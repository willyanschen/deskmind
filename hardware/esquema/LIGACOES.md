# Lista de ligações e soldas — DeskMind (produto: Waveshare ESP32-S3-LCD-1.28 + mic + amp + alto-falante + bateria + 2 botões)

Criada em 2026-12-15. Estados: **MODELADO** (fio no CAD da variante T=6,7), **FALTA** (precisa existir e não está no CAD), **SUPOSTO** (valor/posição escolhido por mim, sem fonte), **PENDENTE** (depende de dado que não temos). Funcionamento físico **não verificado**: nada foi montado.
Fontes: esquema V1.1 da Waveshare (J2, H1, H2), `ESQUEMA.md` (§3, §5), TDK AN-000088 (flex do mic), datasheets do projeto.

## 1. Ligações (origem → destino)

| # | Rede | De | Para | Tipo | Estado |
|---|---|---|---|---|---|
| 1 | VBAT | Cabo da bateria (+) | J2 pino 1 (MX1.25) da placa | **plugue** (a célula traz conector) | PENDENTE: conector/passo da célula real e pino 1 físico do J2 |
| 2 | GND | Cabo da bateria (−) | J2 pino 2 | plugue | idem |
| 3 | VBAT | Cabo da bateria (+) | Amp VIN | solda no cabo da bateria (não na aba) | MODELADO na aba (errado vs célula com cabo) → FALTA reroteamento |
| 4 | GND | Placa GND (H2-1/2/20 ou H1-20) | Amp GND | solda | MODELADO (pad nominal) |
| 5 | I2S BCLK | H2-18 (GPIO4) | Amp BCLK **e** Mic SCK | solda | MODELADO (pad nominal) |
| 6 | I2S WS | H2-20 (GPIO5) | Amp LRC **e** Mic WS | solda | MODELADO (pad nominal) |
| 7 | MIC_SD | Mic SD (pino 3 da flex) | H2-19 (GPIO13) | solda | MODELADO (pad nominal) |
| 8 | AMP_DIN | H1-19 (GPIO14) | Amp DIN | solda | MODELADO (pad nominal) |
| 9 | SD_MODE | H1-13 (GPIO17) | Amp SD | solda | MODELADO (pad nominal) |
| 10 | 3V3 | H2-4 | Mic VDD (pino 5 da flex) | solda | MODELADO (pad nominal) |
| 11 | GND | placa | Mic GND (pino 6 da flex) | solda | MODELADO |
| 12 | LR→GND | Mic LR (pino 1 da flex) | Mic GND (pino 6) | **jumper** | MODELADO em 2026-12-15 (antes faltava; sem ele o canal fica flutuante) |
| 13 | SPK+ | Amp OUT+ | Alto-falante + | solda | MODELADO |
| 14 | SPK− | Amp OUT− | Alto-falante − | solda | MODELADO |
| 15 | PTT | H1-17 (GPIO15) | Botão PTT (perna 1) | solda | MODELADO (pad nominal) |
| 16 | GND_BTN | placa GND | Botão PTT (perna 2) | solda | MODELADO |
| 17 | MUTE | H1-15 (GPIO16) | Botão Mute (perna 1) | solda | MODELADO (pad nominal) |
| 18 | GND_BTN | placa GND | Botão Mute (perna 2) | solda | MODELADO |

Pino 1 físico de H1 e H2: **PENDENTE**. Os GPIOs acima (4, 5, 13–17) existem nos headers e não são de strapping; como o ESP32-S3 aceita I2S/GPIO em qualquer pino livre, a atribuição final aos furos pode seguir onde os fios chegarem.

## 2. Componentes que a lista exige e o CAD/BOM não tinha (FALTA)

| Item | Onde | Valor | Origem |
|---|---|---|---|
| Resistor série | BCLK (GPIO4 → amp/mic) | 33 Ω | `ESQUEMA.md` §3 |
| Resistor série | AMP_DIN (GPIO14 → amp) | 33 Ω | `ESQUEMA.md` §3 |
| Pull-down | MIC_SD | 100 kΩ | `ESQUEMA.md` §3 |
| Desacoplamento do amp | Amp VIN–GND, junto ao CI | SUPOSTO 10 µF + 100 nF (conferir no datasheet do MAX98357A, aplicação típica) | suposição |
| GAIN_SLOT do amp | pino GAIN_SLOT | aberto = 9 dB (consistente com o datasheet: 15 dB com VDD, 12 dB com GND nos testes); deixar aberto no MVP | datasheet MAX98357A (leitura parcial) |
| Conector ZIF 6 vias 0,5 mm | flex do mic → fios | Molex 0527450697 (citado na AN-000088); dimensões e passo de solda: datasheet NÃO obtido | AN-000088 |
| Placa do amplificador | MAX98357A + passivos + pads | PROJETO (7,5 × 14 × 1,0, tamanho escolhido por mim); não existe layout | SUPOSTO |
| Chave liga/desliga | — | NÃO há. Decisão provisória: sem chave no MVP (sono profundo por firmware; desligar só descarregando/desconectando) | decisão provisória |

## 3. Erros e riscos que continuam abertos

- Bateria com PCM em fita pode ter ~52 mm (não cabe) — ver `DECISOES.md` (requisito de compra).
- Carga de 500 mA ≈ 0,63 C numa célula de 800 mAh; limite da célula desconhecido.
- 3 toques fio×fio no CAD (a resolver depois dos pads reais).
- Aba de vidro do LCD sai 3,2 mm do círculo: rebaixo no bisel (lasca residual 0,9 mm³).

## 4. Nota elétrica do amplificador (datasheet MAX98357A, p. 16–17)
- **SD_MODE ligado direto num GPIO em nível alto seleciona só a palavra ESQUERDA** do I2S (mono = canal esquerdo; polaridade do LRCLK esquerdo = baixo no MAX98357A). O firmware deve mandar o áudio no canal esquerdo. Para L+R/2 seria preciso um resistor em série grande (RLARGE = 222,2 × VDDIO − 100 kΩ), o que não é o caso aqui.
- Sem BCLK o amp entra em standby automaticamente; remover o LRCLK com BCLK presente pode dar tensão DC na saída (tirar LRCLK e BCLK juntos).

## 5. Estado do roteamento no CAD (variante T=6,7, 2026-12-15, após 10 iterações)
- Os fios dos sinais agora chegam aos **furos reais** de H1/H2 (posições do STEP; pinagem do esquema V1.1), sob **DUAS SUPOSIÇÕES SEM FONTE**: (1) o pino 1 fica na ponta do lado do USB-C (o silk "H1"/"H2" aparece nessa ponta na foto da wiki); (2) os pinos ímpares ficam na coluna externa. A wiki da Waveshare NÃO diz onde está o pino 1. Se a placa real contradisser, só trocar `furo()` em `variante_T6.7/componentes_v06.py`.
- Flex do mic na ordem real dos contatos (1 LR, 2 WS, 3 SD, 4 SCK, 5 VDD, 6 GND) + jumper LR→GND.
- Níveis de altura (mm): botões 8,8; amplificador 9,5; microfone ≥ 10,0; bateria até 8,3; fundo dos componentes ≥ ~11. Pistas do amp ordenadas sem cruzamento (sul→norte: GND, SD_MODE, BCLK, WS, DIN).
- Verificação: fio×peça = 0; fio×fio = 1 toque residual de 0,05 mm (MIC_SD × jumper LR, nível de tolerância; o jumper real é um fio nu/ponte de solda); peça×peça: só a lasca da aba do LCD (0,9 mm³).
- AINDA NÃO feito no CAD: alimentar o VIN do amp pelo VSYS (H2-3). O CAD continua com a derivação na aba da bateria (que na célula real, com cabo e plugue, seria soldada no cabo). Recomendação: usar o VSYS depois de conferir no datasheet do ETA6096 (não está no projeto) a corrente disponível.

## 6. VSYS como alimentação do amplificador (análise do bloco POWER do esquema V1.1, 2026-12-15)
- Lido no esquema: **VSYS = VBAT através do PMOS Q2 (DMP2066LSN)**, com o gate ligado a VBUS por 10 MΩ e o diodo D6 **não montado (NC)**. Com USB ausente o canal conduz; com USB presente o canal desliga e o **diodo de corpo** do PMOS ainda leva VBAT ao VSYS (queda de ~0,3–0,7 V). Ou seja, VSYS ≈ bateria (3,0–4,2 V) nos dois casos, não existe um caminho de potência dedicado a partir do USB. VSYS alimenta o buck MP1605 (3V3) e fica nos headers (H2-3, H1-18); a wiki diz que VSYS também aceita 5 V de entrada externa (o MAX98357A suporta até 5,5 V).
- Consequência: alimentar o amp por VSYS (H2-3) é eletricamente equivalente a derivar da bateria, **sem soldar no cabo da célula**, mas a corrente de pico do amp passa por Q2 (corrente máxima do DMP2066LSN: não lida) e compartilha o nó com o buck de 3V3. Pôr o desacoplamento local no amp (≥10 µF + 100 nF) para não injetar ruído de chaveamento em VSYS.
- NÃO verificado: datasheet do ETA6096 (as páginas de distribuidores bloqueiam o download automático; não contornado). Precisa dele para a tensão/corrente de terminação, o efeito de carga no nó da bateria durante a carga e o ISET real. Baixar o PDF no navegador e colocar em `hardware/datasheets/carregadores/eta6096.pdf`.
- Decisão provisória: usar VSYS (H2-3) para o VIN do amp. Ainda não está no CAD (a derivação na aba da bateria continua lá).

## 7. Atualização (VSYS no CAD, 2026-12-15)
- Testado e DESCARTADO por ora: o furo H2-3 (VSYS) cai sobre a linha de contatos da flex do mic (x ≈ −4,1; y −14,5..−12,0; z 9,2), e o fio colidiu com MIC_WS (−0,20), o jumper LR (−0,25) e BAT_POS (−0,30). O CAD voltou à derivação na aba da bateria (1 toque residual de 0,05 mm). Para usar VSYS: reposicionar a flex do mic (outra raia de saída) ou usar H1-18 (VSYS do outro header, do lado dos botões). Continua sendo a recomendação elétrica.

## 8. VSYS pelo H1-18 (2026-12-15)
- Testado e descartado no CAD: sem colisão fio×peça, mas o fio tocou PTT_GND e MUTE_GND (−0,5 mm no nível 8,7; −0,6 no 10,1), pois o H1-18 fica entre os pinos dos botões (H1-17, H1-20). Não é problema de altura. O CAD segue com a derivação na aba da bateria. Tentativa guardada em `variante_T6.7/componentes_v06.vsys_h1_18_tentativa.py`. Na montagem real o VSYS continua sendo a recomendação (fio livre, sem emenda no cabo da célula).

## 9. Passivos no CAD (2026-12-15)
- Placa do amp (variante T=6,7): 6 passivos 0603 (1,6 × 0,8 × 0,5 mm) em `Amp_passivos`: 10 µF e 100 nF (desacoplamento do VIN), 2 × 33 Ω (série em BCLK e DIN) e 100 kΩ (pull-down de MIC_SD). TODOS os valores e posições são SUPOSTOS (a placa do amp não tem layout; os fios não passam pelos resistores no modelo, eles só ocupam o espaço). O passivo antigo da direita invadia a borda da placa em 0,25 mm e foi recuado.
- Verificação: fio×peça 0; fio×fio 1 toque (0,05 mm, MIC_SD × jumper); peça×peça só a lasca da aba do LCD. 250 sólidos.
- Falta: confirmar os valores no datasheet do MAX98357A/ICS-43434 (o pull-down de 100 kΩ e os 33 Ω são prática de projeto, não requisito lido) e o desenho do land pattern.

## 10. ETA6096 — o que o datasheet diz (lido em 2026-12-15; `hardware/datasheets/carregadores/eta6096.pdf`)
**Fato (datasheet, 8 págs.):**
- Carregador chaveado (buck) de Li-Ion de 1 célula, até 2,5 A, entrada até 32 V com OVP, DFN3×3-10. **Não tem caminho de potência nem pino de sistema**: os pinos são VIN, PMID, PGND, SW, BATS (sensor da bateria), ISET, STAT, AGND. A saída vai da chave SW por um indutor ao terminal + da bateria.
- Tensão de carga (CV) 4,21 V (4,17–4,25). Pré-carga a 200 mA abaixo de 2,9 V. Corrente de terminação **130 mA** fixa; recarrega quando a bateria cai 160 mV abaixo do fim de carga.
- ISET: R = 82 kΩ → 2 A; R = 150 kΩ → 1,2 A (pontos da tabela; a fórmula não está escrita no texto lido). STAT fica baixo carregando e em alta impedância ao terminar.
**Análise (não vem do datasheet):**
- Interpolando os dois pontos (≈ 164–180 A·kΩ / R), o R3 = 360 kΩ da Waveshare V1.1 dá ≈ 0,45–0,5 A: **coerente com os 500 mA confirmados pela Waveshare**. É estimativa, não fórmula do fabricante.
- Como o ETA6096 não separa a carga do sistema, qualquer carga ligada à bateria ou ao VSYS (amp, ESP32) soma-se à corrente da bateria: se o sistema puxar ≥ 130 mA durante a carga, a terminação não dispara e a célula fica em CV a 4,21 V. O datasheet NÃO fala disso; é consequência da topologia. Isso vale igualmente para o amp ligado em VSYS (via Q2) ou na aba da bateria: **o VSYS não traz vantagem elétrica sobre a derivação na bateria**. A vantagem é só mecânica (sem solda no cabo da célula).
- Não há temporizador de segurança descrito no texto lido; a proteção da célula depende do PCM.
**Pendente:** faixa de temperatura da carga (NTC não existe no circuito lido).
**Pág. 4 lida (2026-12-15):** NÃO traz a curva do ISET; só gráficos típicos com Vin = 5 V e Iset = 2 A: pré-carga ≈ 0,2 A abaixo de ≈ 2,9 V, corrente constante até ≈ 4,2 V e queda a zero; eficiência ≈ 85–93 % (pico ≈ 94 % perto de 4,2 V); ciclo completo de uma célula de 5600 mAh a 2,15 A ≈ 3,6 h (CC ≈ 2,2 h + cauda). A fórmula do ISET continua sem fonte; o R3 = 360 kΩ fica como estimativa coerente com os 500 mA da Waveshare.

**Estimativa do ISET (2026-12-16, ajuste de 3 pontos; não é fonte oficial):** com 82 kΩ = 2 A, 150 kΩ = 1,2 A (datasheet, p. 2) e 360 kΩ ≈ 0,5 A (Waveshare), I ≈ 180/R ou I ≈ 204/(R + 20) (R em kΩ, I em A). Tensão do pino ISET em carga normal 0,8 V; ≥ 1 V para a carga (p. 3). Para ≤ 250 mA (célula PKCell LP503035): R3 ≈ 820 kΩ dá ≈ 220–243 mA. Terminação fixa em 130 mA (típ.) e pré-carga 200 mA (p. 2). Falta: encapsulamento e posição do R3 na placa; medir a corrente real.

## 11. Passivos conferidos nos datasheets (2026-12-15)
**Fato (datasheet MAX98357A, `amplificadores/max98357a.pdf`):** bypass do VDD com 0,1 µF e 10 µF ("algumas aplicações podem precisar só do 10 µF"); SD_MODE ligado direto em nível alto = canal esquerdo, e se VDD puder ficar abaixo de VDDIO (ex.: VDD < 3,0 V com VDDIO = 3,3 V) é preciso ~2 kΩ em série com SD_MODE; SD_MODE tem pull-down interno de ~100 kΩ.
**Fato (datasheet ICS-43434, `microfones/ics-43434.pdf`):** pull-down de 100 kΩ na linha SD (10 kΩ se precisar descarregar mais rápido); 0,1 µF X7R ou melhor entre VDD e GND, o mais perto possível do pino, sem vias.
**Análise:** com a bateria entre 3,0 e 4,2 V alimentando o amp (VDD) e SD_MODE vindo do GPIO17 a 3,3 V, a ponta final da descarga viola a condição de VDD > VDDIO: o 2 kΩ em série vale ser montado. Os 33 Ω em BCLK e DIN continuam sem fonte (opcionais).
**CAD:** `Amp_passivos` agora com 7 peças 0603 (10 µF, 100 nF, 2 × 33 Ω, 100 kΩ, 2 kΩ + 1 de reserva do desacoplamento); o 100 nF do microfone NÃO está no CAD (não sei se a flex já o traz). Verificação: fio×peça 0; fio×fio 1 (0,05 mm); peça×peça só a lasca da aba do LCD; 251 sólidos. Coube na placa de 7,5 × 14 mm sem ajuste.
