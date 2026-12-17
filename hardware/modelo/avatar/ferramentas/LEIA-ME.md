# Ferramentas do avatar (sprites do firmware)

Geram os `.bin` de `src/firmware/assets/ref4/` a partir de `hardware/modelo/avatar/robo-pixelado-4.jpeg`.
Python com Pillow e numpy (testado com Pillow/numpy num venv; rode com `python -I`). Tudo roda **dentro de `sprites_ref4/`**.

| Ordem | Script | O que faz |
|---|---|---|
| 1 | `extrai4c.py <jpeg> <pasta_saida>` | Divide a prancha em 9 quadros 128x120 (mediana 3x3 no centro de cada celula, 160 cores). Copie os `q{k}.png` gerados para `sprites_ref4/q{k}_orig.png` |
| 2 | `maos2.py` | Separa corpo e maos (camadas), monta `q2/q4.bin`, `m20..m82.bin`, `maos2_meta.txt`. Dentro da zona das maos usa `orig_media/` (extracao antiga, por media) |
| 3 | `placas.py` | Placas do visor sem olhos/boca: `p0,p1,p3,p5.bin` |
| 4 | `sil.py` | Silhuetas da cabeca: `s0..s8.bin` |
| 5 | `atualiza_camadas.py` | Copia os metadados das camadas para `CAMADAS` em `quadros.rs` |

Depois copie `q*.bin`, `m*.bin`, `p*.bin`, `s*.bin` para `src/firmware/assets/ref4/` e recompile.
Verificado em 2026-12-16: os passos 2 a 4, a partir de `sprites_ref4/`, regeneram os 31 `.bin` do firmware **idênticos byte a byte**.
Os PNG `q*_corpo/_placa/_orig` e `orig_media/` sao entradas/saidas intermediarias: nao apague `q*_orig.png` nem `orig_media/`.
