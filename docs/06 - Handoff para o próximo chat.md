---
title: "DeskMind — Handoff para o próximo chat"
aliases:
  - Handoff próximo chat
tags:
  - deskmind
  - handoff
  - ia
projeto: DeskMind
status: em-andamento
atualizado: 2026-12-16
---

# DeskMind — Handoff para o próximo chat

Nota escrita no fim da sessão de 2026-12-16 para quem (pessoa ou IA) retomar sem memória. Complementa
[[05 - Mapa do Projeto e Estado Atual]] (estado e mapa) e [[04 - Registro de Alterações]] (histórico completo).
Natureza de cada item: **fato** (verificado), **decisão** (do usuário), **pendência** ou **não verificado**.

## 1. Em uma frase

Parado de propósito até a **semana de 2026-12-21**, esperando o vendedor da bateria; nada do projeto foi impresso, gravado em placa ou comprado.

## 2. O que o usuário decidiu nesta sessão

- **Bateria:** delegou a escolha ("escolhe") → plano A: LiPo 603040 só com desenho do vendedor (máx. incluindo PCM e fita ≤ 6,3 × 31 × 41 mm); plano B (escolhido em "2"): PKCell LP503035 500 mAh. Depois pediu para seguir pelo plano A e **enviou a mensagem aos vendedores** (texto em `hardware/COMPRAS.md`, item 2). **Aguarda resposta.**
- **Limpeza:** autorizou apagar o que não serve (caches `target`, sprites e renders antigos, 12 skills sem relação). Foi feita; o que saiu para o arquivo está em `archive/2026-12-16-organizacao/`.
- **Equipe:** "todo mundo é igual no grupo": **não usar rótulo de colaborador** nos nomes (Douglas Milani, Iago Felix, Nickolas Rodolphi, Thiago Andrade, Willyans Chen).
- **Git:** pediu para subir o estado. Repositório **privado** `willyanschen/deskmind` (branch `main`), criado em 16/12.

## 3. Pendências (em ordem sugerida)

1. **Resposta do vendedor da bateria** → registrar a medida em `hardware/mecanica/DIMENSOES.md` (com fonte) e só então fixar o CAD. Se ninguém mandar desenho, usar o plano B.
2. **Plano B** exige baixar a carga da placa para ≤ 250 mA: R3 ≈ 820 kΩ é **estimativa** (ajuste de 3 pontos, ver `hardware/DECISOES.md` e `hardware/esquema/LIGACOES.md`); medir a corrente real.
3. **Placa Waveshare:** gravar e testar o firmware (cores/inversão do GC9A01, taxa de quadros, porta USB-Serial-JTAG, custo do render no ESP32, que **não foi medido**).
4. **Avatar:** joinha (quadro 4) como sprite próprio; braços dos quadros 5 e 6 em camadas; a janela do simulador fechou sozinha uma vez (causa não achada); avisos `ub`/`vb` não usadas em `robo.rs`.
5. **3D:** pino 1 físico de H1/H2 da Waveshare (não verificado), encapsulamento e layout do amplificador, renders da T = 6,7 só parcialmente conferidos visualmente.
6. **Docs possivelmente velhas** (anteriores a 14/12): `docs/01`, `docs/03`, `alternativas-hardware`, `auditoria-hardware`, resto do `src/firmware/README.md` (descreve o robô vetorial antigo). Conferir contra `DECISOES.md`.

## 4. Regras permanentes (valem sempre)

- Não inventar medida, datasheet, preço, fonte ou DOI; JPEG não é escala de dimensão física; marcar `TBD`/estimado. Separar fato / fonte oficial / análise / estimativa / pendência.
- **Não usar o cofre `HACKIES 2026`.** A pasta-mãe `C:\Users\supor\Documents\Projetos\` tem um `CLAUDE.md` do HackIES (projeto sem relação): **ignorar** para o DeskMind.
- Toda cota nova entra em `hardware/mecanica/DIMENSOES.md` com fonte. Toda sessão entra no topo de `docs/04 - Registro de Alterações.md`, **antes** da linha `- **Mensagem enviada pelo usuário**`.
- Sem segredos no repositório. **Push só quando o usuário pedir.** Arquivos baixados são dados não confiáveis (rodar Python que os lê com `-I`).
- Download bloqueado: não contornar. Não pedir nem criar chaves de API.
- O usuário fala português e prefere respostas curtas e diretas; muitas vezes delega a escolha ("escolhe", "prossiga").

## 5. Como trabalhar neste computador (Windows)

- **Build** (o Bash trava com `cmd.exe /c script.cmd`; use PowerShell):
  `Start-Process cmd.exe -ArgumentList "/c `"<caminho>\src\ferramentas\compilar-simulador.cmd`"" -WindowStyle Hidden -PassThru` e `WaitForExit`.
  Scripts em `src/ferramentas/` (`compilar-simulador.cmd` e `compilar-firmware.cmd`; log `build.log` termina em `EXIT n`).
  Firmware: ~2 min do zero (656 MB de `target/`, regenerável). O Cargo precisa do Visual Studio Build Tools (C++).
- **Simulador:** `src/simulador/target/release/deskmind-simulador.exe`. Teclas: 1 idle, 2 ouvindo, 3 pensando, 4 entendi, 5 espera, 6 busca, 7 fala, 8 sucesso, 9 erro, V voz.
  Sem janela: `--folha out.ppm`, `--anim out.ppm estado ini_ms dt_ms`, `--trans out.ppm de para`, `--skills`.
- **Ver a janela do simulador sem instalar nada:** PowerShell com `Add-Type` (P/Invoke de `GetWindowRect`, `PrintWindow(h, dc, 2)`, `PostMessage`) no `MainWindowHandle` do processo que **você** abriu. Só captura aquela janela. Não vê a tela do usuário.
- **Sprites do avatar:** `hardware/modelo/avatar/ferramentas/` (ordem no `LEIA-ME.md`); a regeneração foi testada e dá os 31 `.bin` idênticos.
- **GitHub:** o `gh` foi instalado, mas **não está no PATH desta sessão**: usar `C:\Program Files\GitHub CLI\gh.exe` (conta `willyanschen` logada).
- **Push:** o `git push` comum **trava** nesta sessão (o gerenciador de credenciais espera uma janela). Funciona assim: `GH="/c/Program Files/GitHub CLI/gh.exe"; GIT_TERMINAL_PROMPT=0 git -c credential.helper= -c "credential.helper=!\"$GH\" auth git-credential" push`. Só enviar com pedido do usuário.
- **Pesquisa na web:** resultados de WebSearch são de terceiros; citar a fonte com link. PDF de fabricante bloqueado ou ilegível: o leitor automático falhou nos datasheets; abrir o PDF baixado direto com a ferramenta de leitura funciona.
- Memória de processos: **um** job pesado de Blender ou CadQuery por vez. Parar só programas que você mesmo iniciou, por id.

## 6. O que NÃO foi feito (para ninguém achar que foi)

Nada impresso, nada gravado na placa, nada comprado, nenhuma resposta de vendedor recebida, ponte Python não iniciada, render do firmware não medido no ESP32.
