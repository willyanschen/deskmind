import sys, numpy as np
from PIL import Image
from collections import deque
src, out = sys.argv[1], sys.argv[2]
BGC=(30,21,27)
im=Image.open(src).convert('RGB')
NW=128; NH=120
tiles=[]
for k in range(9):
    c,r=k%3,k//3
    x0=340*c+12; y0=340*r+12
    cr=np.asarray(im.crop((x0-1,y0-1,x0+327,y0+298))).astype(int)   # 1 px de margem
    out_=np.zeros((NH,NW,3),np.uint8)
    for j in range(NH):
        for i in range(NW):
            cx=(i+0.5)*326/NW+1; cy=(j+0.5)*297/NH+1
            xs=int(cx); ys=int(cy)
            blk=cr[max(0,ys-1):ys+2,max(0,xs-1):xs+2].reshape(-1,3)
            out_[j,i]=np.median(blk,axis=0)          # mediana 3x3 no centro da celula: borda dura, sem mistura
    t=Image.fromarray(out_)
    a=np.asarray(t).astype(int)
    # fundo: marrom escuro (r>=b-3, luminosidade baixa) ligado as bordas
    lum=a.sum(2)/3
    cand=(lum<75)&(a[:,:,0]>=a[:,:,2]-3)
    m=np.zeros((NH,NW),bool); q=deque()
    for i in range(max(NH,NW)):
        for p in [(0,i),(NH-1,i),(i,0),(i,NW-1)]:
            if p[0]>=NH or p[1]>=NW: continue
            if cand[p] and not m[p]: m[p]=True; q.append(p)
    while q:
        y,x=q.popleft()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<NH and 0<=xx<NW and cand[yy,xx] and not m[yy,xx]: m[yy,xx]=True; q.append((yy,xx))
    a[m]=BGC
    # EFEITOS: tudo que nao esta ligado ao corpo do robo (maior componente, conectividade 8 com dilatacao de 1 px)
    fg=~m
    # conectividade 8 tolerando 1 px de folga (vizinhanca 5x5)
    lab=np.zeros((NH,NW),int); comps=[]
    for y0_ in range(NH):
        for x0_ in range(NW):
            if fg[y0_,x0_] and lab[y0_,x0_]==0:
                cid=len(comps)+1; lab[y0_,x0_]=cid; q=deque([(y0_,x0_)]); pts=[]
                while q:
                    y,x=q.popleft(); pts.append((y,x))
                    for dy in range(-2,3):
                        for dx in range(-2,3):
                            yy,xx=y+dy,x+dx
                            if 0<=yy<NH and 0<=xx<NW and fg[yy,xx] and lab[yy,xx]==0:
                                lab[yy,xx]=cid; q.append((yy,xx))
                comps.append(pts)
    big=max(range(len(comps)),key=lambda i:len(comps[i]))
    for ci,pts in enumerate(comps):
        if ci==big: continue
        ys=[p_[0] for p_ in pts]; xs=[p_[1] for p_ in pts]
        print('tile',k,'efeito removido: x',min(xs),max(xs),'y',min(ys),max(ys),'px',len(pts))
        for (y,x) in pts: a[y,x]=BGC
    # CAIXAS: efeitos colados ao corpo (ondas, setas orbitais), apagados a mao; (x0,y0,x1,y1) em px do quadro
    CAIXAS={1:[(108,45,127,82)],5:[(106,78,118,92)]}
    for (x0_,y0_,x1_,y1_) in CAIXAS.get(k,[]): a[y0_:y1_+1,x0_:x1_+1]=BGC
    if k==2:
        for y in range(0,17):
            for x in range(49,84):
                if not (61<=x<=70 and 3<=y<=16): a[y,x]=BGC
    tiles.append(a.astype(np.uint8))
mos=Image.fromarray(np.concatenate(tiles,0).astype(np.uint8))
qz=mos.quantize(160,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
b=np.asarray(qz)
# garante fundo exato
for k in range(9):
    t=b[k*NH:(k+1)*NH].copy()
    d=np.abs(t.astype(int)-np.array(BGC)).sum(2)
    t[d<14]=BGC
    Image.fromarray(t).save(f'{out}/q{k}.png')
    # RGB565 little endian
    r=(t[:,:,0]>>3).astype(np.uint16); g=(t[:,:,1]>>2).astype(np.uint16); bb=(t[:,:,2]>>3).astype(np.uint16)
    v=(r<<11)|(g<<5)|bb
    open(f'{out}/q{k}.bin','wb').write(v.astype('<u2').tobytes())
sheet=Image.new('RGB',(NW*3,NH*3))
for k in range(9): sheet.paste(Image.open(f'{out}/q{k}.png'),((k%3)*NW,(k//3)*NH))
sheet.resize((NW*9,NH*9),Image.NEAREST).save(out+'/folha.png')
