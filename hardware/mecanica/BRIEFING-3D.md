# Briefing do modelo 3D — contrato para o Claude/Blender

Este briefing só vale depois que `hardware/mecanica/DIMENSOES.md` estiver
preenchido com as dimensões oficiais ou medidas. O modelo 3D **não substitui**
medição real nem esquema elétrico.

## Entradas obrigatórias

1. `hardware/DECISOES.md` — arquitetura e escolhas (tela, placa, bateria, carga).
2. `hardware/mecanica/DIMENSOES.md` — registro de dimensões e fontes.
3. `hardware/modelo/dock/modelo-dock.jpeg` — forma/estilo do dock.
4. `hardware/modelo/avatar/robo-pixelado.jpeg` — avatar da tela (não é peça).
5. `latex/secoes/06-produto.tex` — envelope, tolerâncias e requisitos.

## Regras não negociáveis

- Unidade **mm**. **Convenção em uso (2026-12-14):** origem no eixo do puck, X à direita de quem olha a
  tela, Y para cima, Z da face traseira (z = 0) para a tela. Substitui a convenção antiga
  (Z para cima, +Y para a frente), que não casava com o layout.
- Toda cota de componente vem do registro, com fonte. **Proibido** escalar o
  JPEG ou “estimar de olho” e chamar de oficial.
- Datasheet de controlador/CI não define módulo/breakout. Nesses casos, usar o
  desenho do fabricante do módulo ou a medida com paquímetro; se não houver,
  marcar `TBD` e **parar** para medir.
- Bateria sem datasheet é medida; prever inchaço de 0,5 mm e folga de 0,5 mm.
- Modelar primeiro o **envelope** (corpo + conectores + cabos + keep-out) e só
  depois o detalhe estético.
- Nomear cada objeto com o nome do componente; manter a correspondência com o
  registro.
- Separar carcaça, tampa, dock, bateria, PCB, tela, mic, amp, speaker, USB-C,
  pogo e parafusos em objetos distintos.
- Não colocar metal sobre a antena cerâmica da Waveshare nem da DevKitC; prever ventilação e
  separação térmica do carregador.

## Fluxo de trabalho

1. **Blockout paramétrico:** puck Ø 60 × 22 mm (parede 2,0 mm; tampas 1,5 mm) + dock, com os
   envelopes de todos os componentes posicionados.
2. **Encaixe:** rodar a verificação de *bounding boxes* e folgas; corrigir antes
   de detalhar.
3. **Detalhamento:** janela da tela, abertura USB-C, grade do speaker, furo do
   microfone, botões, bossas M2/M2,5, guias da bateria, dobradiça do dock.
4. **Impressão:** verificar paredes, tolerâncias, orientação, suportes e alívio
   de tensão; gerar versão para impressão.
5. **Exportação:** `.blend` editável + `.step`/`.stl`; render de conferência em
   escala 1:1 com uma régua ou cota.

## Prompt base para o Claude

> Leia `hardware/DECISOES.md` e `hardware/mecanica/DIMENSOES.md` antes de criar
> qualquer geometria. Use somente as dimensões registradas; para cada sólido,
> cite a linha do registro e a fonte. Se faltar uma cota, não invente: marque
> `TBD`, liste o que precisa ser medido e continue apenas o blockout. Modele em
> mm, com origem no centro da base do puck. Entregue um script Python
> paramétrico do Blender, o `.blend` e o `.step`. No final, gere um relatório de
> encaixe com *bounding boxes*, folgas e interseções, e aponte toda cota ainda
> estimada.

## Critérios de aceitação

- [ ] Relatório de encaixe sem interseção entre carcaça, bateria, PCB, tela e
      conectores.
- [ ] Bateria 603040 com folga ≥ 0,5 mm e sem compressão.
- [ ] Tela GC9A01 centralizada e área ativa visível.
- [ ] USB-C/pogo acessíveis com o plugue/cabo.
- [ ] Microfone com furo e vedação; speaker com volume acústico.
- [ ] Carregador afastado da bateria; ventilação prevista.
- [ ] Bossas e parafusos com acesso de montagem.
- [ ] Nenhuma cota `estimado` usada no encaixe final sem folga ≥ 1 mm.
- [ ] Arquivos `.blend` e `.step`/`.stl` exportados e conferidos em 1:1.
