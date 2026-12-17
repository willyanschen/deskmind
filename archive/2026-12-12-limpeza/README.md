# Arquivo — limpeza de 2026-12-12

Material retirado do fluxo ativo depois da reconciliação documental. Nada aqui é
fonte atual do DeskMind; consulte `docs/`, `hardware/DECISOES.md` e o LaTeX antes
de usar qualquer informação deste arquivo.

## Conteúdo

- `docs/02 - Handoff de pesquisa para OpenCode.md`: diagnóstico e prompt
  históricos da etapa de integração. Foi substituído por
  `docs/03 - Auditoria e Skills.md`.
- `datasheets/telas/st7735.pdf`: alternativa de display descartada.
- `datasheets/telas/ssd1306.pdf`: alternativa OLED descartada.
- `datasheets/microfones/max9814.pdf`: alternativa analógica descartada.
- `datasheets/microfones/sph0641lu4h-1.pdf`: alternativa PDM descartada.
- `datasheets/amplificadores/pcm5102a.pdf`: DAC da alternativa analógica.
- `datasheets/amplificadores/pam8403.pdf`: amplificador analógico descartado.
- `datasheets/amplificadores/pam8302a.pdf`: amplificador analógico descartado.
- `datasheets/carregadores/bq24074.pdf`: carregador arquivado; a XIAO já tem
  carga e power-path integrados.
- `datasheets/carregadores/ip5306.pdf`: alternativa de power bank descartada.
- `datasheets/carregadores/mcp73831.pdf`: alternativa de carga descartada.

## Mantidos no fluxo ativo

- Bancada: DevKitC-1, ST7789V, INMP441, MAX98357A e TP4056.
- Produto: XIAO ESP32S3, GC9A01, ICS-43434, MAX98357A e carga integrada da XIAO.
- Alternativa ainda discutida nas decisões: NCR18650B (bateria para corpo
  maior). O BQ24074 está arquivado.

## Backup removido

O backup `backups/2026-12-12-pre-reconciliacao/` foi validado e removido nesta
limpeza. Ele continha 66 arquivos de texto/configuração anteriores à
reconciliação.
