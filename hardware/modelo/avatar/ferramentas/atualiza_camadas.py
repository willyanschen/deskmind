"""Copia os metadados das camadas das maos (maos2_meta.txt) para CAMADAS em src/firmware/src/quadros.rs.
Rodar a partir de hardware/modelo/avatar/sprites_ref4, depois de maos2.py:  python -I ../ferramentas/atualiza_camadas.py"""
import ast, re, pathlib
raiz = pathlib.Path(__file__).resolve().parents[4]
meta = pathlib.Path('maos2_meta.txt')
M2, M4, M8 = ast.literal_eval(meta.read_text())
nomes = ['20', '21', '22', '40', '41', '42', '80', '81', '82']
q = raiz / 'src/firmware/src/quadros.rs'
t = q.read_text(encoding='utf-8')
for m, n in zip(list(M2) + list(M4) + list(M8), nomes):
    t, c = re.subn(r'Camada \{ x0: -?\d+, y0: -?\d+, w: \d+, h: \d+, px: [\d.]+, py: [\d.]+, dados: include_bytes!\("\.\./assets/ref4/m%s\.bin"\) \}' % n,
                   'Camada { x0: %d, y0: %d, w: %d, h: %d, px: %d.0, py: %d.0, dados: include_bytes!("../assets/ref4/m%s.bin") }' % (m[0], m[1], m[2], m[3], m[4], m[5], n), t)
    assert c == 1, 'camada m%s nao encontrada em quadros.rs' % n
q.write_text(t, encoding='utf-8')
print('quadros.rs atualizado')
