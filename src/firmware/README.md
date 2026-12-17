> **ATUALIZAÇÃO (2026-12-16):** o avatar atual NÃO é mais vetorial. O `robo.rs` desenha **sprites em pixel art** (9 quadros
> 128×120 extraídos de `hardware/modelo/avatar/robo-pixelado-4.jpeg`, `assets/ref4/`), em **camadas** (corpo, cabeça, mãos
> articuladas, rosto, efeitos em `fx.rs`), com molas e a 2×. As seções abaixo sobre o robô vetorial e sobre os `.bin` "legado" estão
> **desatualizadas**; vale o código e o `docs/04 - Registro de Alterações.md`. Visão geral: `docs/05 - Mapa do Projeto e Estado Atual.md`.

# Firmware DeskMind (Rust, `esp-hal` 1.x, `no_std`)

> **Estado (2026-12-16): COMPILA** para o ESP32-S3 (`cargo build --release`, Rust Xtensa 1.100, esp-hal 1.3), 0 erros.
> **Ainda NÃO foi gravado nem testado em placa**: cores/inversão do painel, pinos, **taxa de quadros** e a
> porta USB-Serial-JTAG só se confirmam com o hardware. O robô é **vetorial com anti-aliasing, desenhado em
> código a 240×240** (sem imagens) e animado por molas; `src/simulador/` roda a mesma lógica numa janela do PC.
> Não usa Slint nem LVGL (ver §6). Build no Windows: Visual Studio Build Tools (C++), `espup` e o GCC Xtensa
> no PATH (`%USERPROFILE%\.rustup\toolchains\esp\xtensa-esp-elf\bin`).

Alvo padrão: **Waveshare ESP32-S3-LCD-1.28** (GC9A01A 240×240 redonda). Pinos do painel, conforme a
wiki oficial: DC = GPIO8, CS = GPIO9, CLK = GPIO10, MOSI = GPIO11, RST = GPIO12, BL = GPIO40.
Comandos pela porta **USB-C** (USB-Serial-JTAG: a placa não tem chip USB-UART).

## Arquivos

```
src/firmware/
├─ Cargo.toml                 dependências e features (tela-*, entrada-*)
├─ rust-toolchain.toml        toolchain "esp" (espup)
├─ .cargo/config.toml         alvo xtensa-esp32s3-none-elf, runner espflash
├─ assets/                    (legado) 36 sprites .bin; NÃO são mais usados pelo firmware
└─ src/
   ├─ main.rs      init (SPI/painel/porta serial), laço de quadros a ~30 Hz, despacho de comandos
   ├─ protocol.rs  parser das linhas CMD:...
   ├─ avatar.rs    State + SubState + SkillMode; animador por MOLAS (spring dynamics), piscadas, eventos de transição
   ├─ display.rs   FrameBuf (back buffer 240x240 RGB565) e flush
   ├─ vec.rs       primitivas vetoriais com anti-aliasing (círculo, cápsula, retângulo arredondado, arco...)
   ├─ robo.rs      desenho do robô e dos adereços a partir dos parâmetros do Avatar
   └─ skills.rs    Pomodoro, Chat, Clima, Alarme, Hardware + efeitos por pose
```

## 1) O robô (vetorial, animado por molas) e o simulador no PC

Sem imagens: `robo.rs` desenha cabeça, visor, olhos, boca, antena, orelhas, torso, braços (ombro-cotovelo-mão),
pernas e adereços como formas suavizadas (distância assinada, anti-aliasing). Cada parâmetro (inclinação da
cabeça, ângulo dos braços, abertura dos olhos, escala do corpo...) é uma **mola amortecida** em `avatar.rs`:
trocar de pose só muda os alvos, e o corpo chega lá com overshoot (squash & stretch, bounce, "?" elástico).
Eventos de transição: piscada de 2 quadros, impulso de squash, varredura ciano no visor, adereços com fade e
passagem por "entendi" (380 ms) entre Pensando e a execução. Cores no azul-marinho da folha de referência.

```powershell
cd src\simulador
cargo build --release                                   # Rust stable (MSVC); janela 480x480
target\release\deskmind-simulador.exe                    # teclas (ver terminal) ou digite CMD:... no terminal
target\release\deskmind-simulador.exe --folha saida.ppm  # folha das 11 poses + tempo de render no PC
```

Os scripts `hardware/modelo/avatar/crop_sprites.py` e `prepare_sprites_v2.py` (recorte da
`robo-pixelado.jpeg`) e `src/firmware/assets/` ficam como legado: o firmware atual não os usa.

## 2) Preparar a toolchain (feito nesta máquina em 2026-12-15, exceto o Build Tools)

```powershell
# Rust (rustup), espup 0.19.0 e espflash 4.7.0 foram instalados com binários prontos.
espup install --targets esp32s3 --export-file $HOME/export-esp.sh   # feito: toolchain "esp" + GCC + LLVM
# Em cada shell novo (Git Bash):  source ~/export-esp.sh   — e garanta ~/.cargo/bin no PATH
```

## 3) Compilar e gravar

```powershell
cd "C:\Users\supor\Documents\Projetos\ESP32 DeskMind\src\firmware"
cargo build --release                       # padrão: Waveshare (tela-gc9a01 + entrada-usb)
cargo run --release                         # grava com espflash e abre o monitor

# Bancada: DevKitC-1 + ST7789 1,69" com ponte USB-UART (AJUSTE os pinos em main.rs antes!)
cargo run --release --no-default-features --features "tela-st7789,entrada-uart0"
```

Se as cores saírem **negativas** ou com **azul↔vermelho**, ajuste `INVERTER` / `BGR` no topo de `main.rs`.
Para o tamanho do binário (≈1,1 MB), a tabela de partições padrão do `espflash` basta.

## 4) Protocolo serial (115200 8N1 na UART0; na USB-C qualquer taxa)

Uma linha por comando, terminada em `\n`. `CMD:` é opcional; maiúsculas/minúsculas tanto faz.
Respostas: `OK`, `OK <dados>` ou `ERR <motivo>`.

| Comando | Efeito |
|---|---|
| `CMD:IDLE`, `LISTEN`, `THINK`, `UNDERSTOOD`, `WAIT`, `SEARCH`, `TALK`, `SUCCESS`, `ERROR` | pose com transição |
| `CMD:VOICE:LISTEN` → `CMD:VOICE:THINK` → `CMD:VOICE:RESPOND:texto` | assistente de voz: ondas cyan, engrenagem/pontos, balão com texto digitado |
| `CMD:TEXT:Olá` | atalho de `VOICE:RESPOND` |
| `CMD:SKILL:POMODORO:START:25[:5]`, `PAUSE` (alterna), `STOP` | foco com livro e anel que diminui; fim: sinos + comemoração; depois `REST` dormindo (Zzz) |
| `CMD:SKILL:MONITOR:CPU:xx:TEMP:yy:BAT:zz` (qualquer subconjunto) | CPU < 30 % relaxado; > 85 % suando; bateria < 15 % triste, sonolento, ícone piscando |
| `CMD:SKILL:WEATHER:SUNNY\|CLOUDY\|RAINY\|STORM\|SNOW[:temp]` | sol: óculos escuros; chuva: guarda-chuva e gotas; tempestade: assustado + raio; neve |
| `CMD:SKILL:ALARM:TRIGGER:texto` | pulando e tremendo, sinos piscando; `CMD:DISMISS` ou 20 s |
| `CMD:PET:FEED`, `PLAY`, `PET` (`CMD:SKILL:PET` só abre) | tamagotchi: fome/humor/descanso caem sozinhos; pede comida (bateria) ou brincadeira (bola) |
| `CMD:SKILL:OFF`, `CMD:DISMISS`, `CMD:STATUS` | encerra a skill / dispensa / mostra estado |

Legado ainda aceito: `LISTEN`, `THINK`, `SUCCESS`, `TALK`, `IDLE`, `SKILL:POMODORO:25`, `SKILL:HW`, `HW:CPU:n`.

## 5) Como testar (simulador ou monitor serial)

1. **Idle:** o robô respira (±2,5 px, escala ±2 %), balança a antena e pisca a cada 3–6 s.
2. **Voz:** `CMD:VOICE:LISTEN` → `CMD:VOICE:THINK` → `CMD:VOICE:RESPOND:Bom dia! Hoje o tempo está ótimo.`
3. **Pomodoro curto:** `CMD:SKILL:POMODORO:START:1:1`, depois `CMD:SKILL:POMODORO:PAUSE`.
4. **Monitor:** `CMD:SKILL:MONITOR:CPU:92:TEMP:81:BAT:60`, depois `...CPU:10:TEMP:40:BAT:10`.
5. **Clima/alarme/pet:** `CMD:SKILL:WEATHER:RAINY:19`, `CMD:SKILL:ALARM:TRIGGER:Reunião`, `CMD:PET:FEED`.

## 6) Limitações conhecidas (honestas)

- **Compila, mas não foi testado em placa.** Pinos, cores (`INVERTER`/`BGR` em `main.rs`) e USB-Serial-JTAG a confirmar.
- **Desempenho não medido no ESP32.** No PC o quadro leva ~0,6 ms; no ESP32-S3 (240 MHz, `sqrt` por software)
  estimo algo como 8–20 quadros/s, **sem medição**. Sem DMA nem render parcial; o envio ao painel é bloqueante.
  Se ficar lento: reduzir caixas de desenho, renderizar a 120×120 e ampliar, ou enviar só a área suja.
- **Slint/LVGL não foram usados:** compilar Slint para ESP32 `no_std` não foi verificado aqui, e o caminho
  `embedded-graphics` já compila e roda no simulador. Não há `app.slint`.
- Sem sprites da folha de referência: o visual é uma interpretação vetorial do estilo das referências, não uma cópia.
- Memória: `FB` 115 KB em RAM interna; o `bss` total ficou em ~400 KB (inclui pilha/heap do `esp-hal`) — conferir com a placa.
- Texto com acentos usa fontes Latin-1; caracteres fora disso não aparecem. O ESP32 continua sem chaves de API.


## Atualização 2026-12-16: robô em busto

O robô agora é um **busto** (cabeça + ombros, folha `robo-pixelado-4.jpeg`), com nove expressões mais `Shock`. Os trechos acima que falam de corpo inteiro, pernas ou braços por ângulo estão desatualizados: as mãos seguem alvos por IK (`HLX/HLY/HRX/HRY`). Simulador: `deskmind-simulador --folha out.ppm` (16 expressões) e `--skills out.ppm` (6 skills). Clock SPI em `SPI_MHZ` (`main.rs`, 40). Continua sem teste em placa.


## Atualização 2026-12-16 (2): avatar com os pixels da referência

O busto agora vem dos 9 quadros de `robo-pixelado-4.jpeg` (`assets/ref4/*.bin`, `quadros.rs`), movidos por mola e misturados nas transições; a descrição vetorial do robô acima vale só para os props. Sem teste em placa.
