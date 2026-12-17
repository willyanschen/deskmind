import numpy as np
from PIL import Image
from collections import deque
BG=np.array((30,21,27)); Y=[96,96,97,96,96,96,95,102,97]
viz=Image.new('RGB',(128*3*3,120*3*3))
for k in range(9):
    f=f'q{k}_corpo.png' if k in (2,4) else f'q{k}_orig.png'
    a=np.asarray(Image.open(f).convert('RGB'))
    nb=(np.abs(a.astype(int)-BG).sum(2)>14)
    nb[Y[k]:,:]=False
    # fundo conectado as bordas (dentro da regiao da cabeca) = fora; o resto = silhueta (fecha buracos)
    fora=np.zeros_like(nb); q=deque()
    for y in range(Y[k]):
        for x in (0,127):
            if not nb[y,x]: fora[y,x]=True; q.append((y,x))
    for x in range(128):
        for y in (0,Y[k]-1):
            if not nb[y,x] and not fora[y,x]: fora[y,x]=True; q.append((y,x))
    while q:
        y,x=q.popleft()
        for dy,dx in((-1,0),(1,0),(0,-1),(0,1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<Y[k] and 0<=xx<128 and not nb[yy,xx] and not fora[yy,xx]:
                fora[yy,xx]=True; q.append((yy,xx))
    sil=np.zeros((120,128),bool); sil[:Y[k]]=~fora[:Y[k]]
    # remove pecas soltas fora da cabeca (efeitos residuais): fica o maior componente 8-conexo
    lab=np.zeros_like(sil); best=None
    seen=np.zeros_like(sil)
    for y0 in range(120):
        for x0 in range(128):
            if sil[y0,x0] and not seen[y0,x0]:
                cc=[]; qq=deque([(y0,x0)]); seen[y0,x0]=True
                while qq:
                    y,x=qq.popleft(); cc.append((y,x))
                    for dy in(-1,0,1):
                        for dx in(-1,0,1):
                            yy,xx=y+dy,x+dx
                            if 0<=yy<120 and 0<=xx<128 and sil[yy,xx] and not seen[yy,xx]:
                                seen[yy,xx]=True; qq.append((yy,xx))
                if best is None or len(cc)>len(best): best=cc
    sil[:]=False
    for y,x in best: sil[y,x]=True
    open(f's{k}.bin','wb').write(sil.astype(np.uint8).tobytes())
    v=a.copy(); v[~sil]=(v[~sil]*0.35+np.array([0,120,0])*0.65).astype(np.uint8)
    viz.paste(Image.fromarray(v).resize((384,360),Image.NEAREST),((k%3)*384,(k//3)*360))
viz.save('sil.png')
print('ok')
