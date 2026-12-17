# Ponte Python (PC — DeskMind)

**Ainda não implementada.** Esta pasta está reservada para a ponte Python.

## Especificação

- LaTeX: `latex/secoes/05-software.tex`, `sec:ponte` e `sec:extensoes`.
- Módulos previstos: servidor WebSocket, fila de áudio/VAD, ASR, planejador
  (LLM opcional), validador de JSON, executor com allowlist, TTS, configuração.
- Funcionalidades estendidas: e-mail, busca web, fontes acadêmicas, IA local,
  geração de documentação.
- Segurança: o LLM **propõe**; a ponte **valida**; sem shell livre; chaves no
  DPAPI/Credential Manager; confirmação em camadas.

## Stack prevista

Python, `websockets`, `whisper.cpp` (binding ou subprocesso), Piper, `pywinauto`
(backends `win32`/`uia`), `Start-Process`, Ollama/LM Studio via API compatível
com OpenAI.

## Estrutura de pastas da especificação

Ver `sec:ponte` no LaTeX (`deskmind-bridge/`). Criar apenas quando o
desenvolvimento começar.
