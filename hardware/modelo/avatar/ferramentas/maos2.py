import numpy as np
from PIL import Image, ImageDraw
from collections import deque
BG=np.array((30,21,27))
def rgb565(a):
    r=(a[:,:,0]>>3).astype(np.uint16); g=(a[:,:,1]>>2).astype(np.uint16); b=(a[:,:,2]>>3).astype(np.uint16)
    return (r<<11)|(g<<5)|b
def poly(pts):
    im=Image.new('L',(128,120),0); ImageDraw.Draw(im).polygon(pts,fill=255); return np.asarray(im)>0
def dilata(m):
    d=m.copy(); d[1:,:]|=m[:-1,:]; d[:-1,:]|=m[1:,:]; d[:,1:]|=m[:,:-1]; d[:,:-1]|=m[:,1:]; return d
def propaga(img,fonte,destino):
    """preenche `destino` com as cores de `fonte` (vizinho conhecido mais proximo)"""
    out=img.copy(); known=fonte.copy(); q=deque(zip(*np.nonzero(known)))
    while q:
        y,x=q.popleft()
        for dy,dx in ((-1,0),(1,0),(0,-1),(0,1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<120 and 0<=xx<128 and destino[yy,xx] and not known[yy,xx]:
                known[yy,xx]=True; out[yy,xx]=out[y,x]; q.append((yy,xx))
    return out
def fundo_de(k,todas,a):
    ref=np.asarray(Image.open('q0_orig.png').convert('RGB')).astype(int)
    anel=todas.copy()
    for _ in range(5): anel=dilata(anel)
    anel&=~todas
    best=None
    for dy in range(-7,8):
        for dx in range(-9,10):
            sh=np.roll(np.roll(ref,dy,0),dx,1)
            d=np.abs(sh-a.astype(int)).sum(2)[anel].mean()
            if best is None or d<best[0]: best=(d,dy,dx)
    print('alinhamento quadro0->',k,best)
    rec=np.roll(np.roll(ref,best[1],0),best[2],1).astype(float)
    # ajusta o tom linha a linha pelos pixels vizinhos do buraco (sem emenda visivel)
    for y in range(120):
        hole=np.nonzero(todas[y])[0]
        if hole.size==0: continue
        viz=np.zeros(128,bool)
        for x in range(max(0,hole.min()-4),min(128,hole.max()+5)):
            if not todas[y,x] and abs(x-hole.min())<=4 or (not todas[y,x] and abs(x-hole.max())<=4): viz[x]=True
        viz&=~todas[y]
        if viz.sum()>=2:
            vz=a[y][viz].astype(float)
            if vz.mean()>90:                      # so em linhas de queixo/corpo claros (nao no fundo escuro)
                off=np.clip((vz-rec[y][viz]).mean(0),-20,20)
                rec[y][todas[y]]+=off*0.9
    return np.clip(rec,0,255).astype(np.uint8)
def particiona(k,particoes,pivos,nomes):
    """particoes: lista (de baixo p/ cima) de mascaras disjuntas. Gera corpo sem maos e uma camada por parte
    (cada camada cobre sua parte + a area das de cima, preenchida por propagacao, para nao abrir buracos)."""
    a=np.asarray(Image.open(f'q{k}_orig.png').convert('RGB')).copy()
    # detalhe fino da mao: a extracao nova (mediana) serrilha; dentro da zona das maos usa a extracao antiga (media)
    zona=np.zeros((120,128),bool)
    for q_ in particoes: zona|=q_
    for _ in range(3): zona=dilata(zona)
    ant=np.asarray(Image.open('orig_media/q%d_orig.png'%k).convert('RGB'))
    a[zona]=ant[zona]
    nb=(np.abs(a.astype(int)-BG).sum(2)>14)
    P=[p&nb for p in particoes]
    orig=[p.copy() for p in P]
    for i in reversed(range(len(P))):   # engorda 1 px (leva o contorno); a camada de cima tem prioridade
        outras=np.zeros((120,128),bool)
        for j,q in enumerate(orig):
            if j!=i: outras|=q
        P[i]=(dilata(orig[i])&nb&~outras)|orig[i]
        for j in range(i+1,len(P)): P[i]&=~P[j]
    todas=np.zeros((120,128),bool)
    for p in P: todas|=p
    todas=dilata(todas)&nb if False else todas
    if k==2:
        corpo=a.copy(); rec=fundo_de(k,todas,a); corpo[todas]=rec[todas]
        # SPRITE PROPRIO: a mao e so o recorte justo (miolo) + um contorno escuro novo de 1 px em volta da silhueta.
        # nenhum pixel de fundo viaja com a mao; a borda e sempre da propria mao.
        for i in range(len(P)): P[i]=orig[i].copy()
        S_=np.zeros((120,128),bool)
        for q_ in P: S_|=q_
        miolo=~dilata(~S_)&S_
        anel=S_&~miolo
        lumi=a.astype(int).sum(2)/3
        src=a.copy()
        troca=anel&(lumi>80)                     # contorno claro/misturado -> contorno escuro uniforme
        src[troca]=(20,34,52)
    else:
        src=a
        corpo=propaga(a,~todas,todas)
    Image.fromarray(corpo).save(f'q{k}_corpo.png')
    open(f'q{k}.bin','wb').write(rgb565(corpo).astype('<u2').tobytes())
    meta=[]
    for i,p in enumerate(P):
        cima=np.zeros((120,128),bool)
        for q in P[i+1:]: cima|=q
        reg=p            # so os pixels da propria peca (sem preencher areas das de cima)
        img=propaga(src.copy(),p,cima)          # area das camadas de cima preenchida com a cor desta camada
        ys,xs=np.nonzero(reg); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
        w,h=int(x1-x0+1),int(y1-y0+1)
        lay=np.full((h,w),1,np.uint16); v=rgb565(img)
        for y,x in zip(ys,xs): lay[y-y0,x-x0]=v[y,x]
        open(f'm{nomes[i]}.bin','wb').write(lay.astype('<u2').tobytes())
        px,py=pivos[i]
        meta.append((int(x0),int(y0),w,h,px-int(x0),py-int(y0)))
    return meta
nb4=None
# ---------------- pensando (quadro 2): antebraco / mao / dedos
def uni(*ps):
    m=np.zeros((120,128),bool)
    for q in ps: m|=poly(q)
    return m
dedos2=uni([(45,89),(47,86),(50,86),(51,89),(51,93),(49,94),(46,93)],
           [(53,92),(55,90),(59,90),(61,92),(61,96),(57,96),(54,95)],
           [(59,89),(62,87),(66,87),(68,89),(68,92),(64,93),(60,92)],
           [(56,97),(58,96),(62,96),(63,99),(61,101),(57,101)],
           [(58,102),(60,101),(63,102),(64,105),(61,107),(58,106)])
mao2=poly([(51,94),(52,95),(57,102),(57,105),(52,111),(50,112),(44,108),(43,102),(45,99)])&~dedos2
ante2=poly([(25,104),(28,97),(36,95),(43,98),(46,109),(48,114),(52,120),(24,120)])&~mao2&~dedos2
M2=particiona(2,[ante2,mao2,dedos2],[(30,118),(47,106),(55,95)],['20','21','22'])
# ---------------- joinha (quadro 4): antebraco / punho / polegar
poleg4=poly([(105,86),(111,86),(111,99),(105,99)])
punho4=poly([(102,99),(105,95),(123,95),(123,114),(108,114),(104,109),(102,104)])&~poleg4
ante4=poly([(99,107),(104,107),(110,111),(114,115),(114,120),(97,120),(97,112)])&~punho4&~poleg4
M4=particiona(4,[ante4,punho4,poleg4],[(105,124),(110,111),(108,98)],['40','41','42'])
# ---------------- mao que arruma o oculos (camadas desenhadas): antebraco / mao / indicador
W,H=24,46
CONT=(20,34,52); BR=(236,242,248); CL=(206,218,232); SOM=(150,168,194); ESC=(108,126,154); CI=(58,232,250); CI2=(30,150,170)
def shape(f):
    im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f(d); return np.asarray(im)>0
fa=shape(lambda d: d.rectangle((5,27,17,45),fill=255))
fm=shape(lambda d:(d.rounded_rectangle((3,13,18,30),radius=5,fill=255),d.rounded_rectangle((3,15,9,22),radius=3,fill=255)))
fi=shape(lambda d: d.rounded_rectangle((7,1,11,17),radius=2,fill=255))
def pinta(mask,fn):
    out=np.zeros((H,W,3),np.uint8)
    for y in range(H):
        for x in range(W):
            if mask[y,x]: out[y,x]=fn(x,y)
    al=mask.copy(); dil=al.copy(); dil[1:,:]|=al[:-1,:]; dil[:-1,:]|=al[1:,:]; dil[:,1:]|=al[:,:-1]; dil[:,:-1]|=al[:,1:]
    out[dil&~al]=CONT
    return out,dil
def cor_m(x,y):
    if x<=8: return BR if y<22 else CL
    if x>=16: return SOM
    if x>=13: return SOM if y>14 else CL
    return CL
def cor_a(x,y):
    if y in (30,): return CI
    if y==31: return CI2
    return SOM if x>=14 else CL
def cor_i(x,y):
    if y in (3,4) and x==8: return (255,255,255)
    return SOM if x>=10 else (BR if x<=8 else CL)
L8=[]
for nome,m,fn in (('80',fa,cor_a),('81',fm,cor_m),('82',fi,cor_i)):
    out,al=pinta(m,fn)
    if nome=='81':
        for y in (17,20,23):
            for x in range(11,18):
                if m[y,x]: out[y,x]=ESC
        for y in range(14,26):
            if m[y,11]: out[y,11]=ESC
        for x in range(4,9):
            if m[22,x]: out[22,x]=ESC
        out[15,5]=(255,255,255)
    lay=np.full((H,W),1,np.uint16); v=rgb565(out)
    for y in range(H):
        for x in range(W):
            if al[y,x]: lay[y,x]=v[y,x]
    open(f'm{nome}.bin','wb').write(lay.astype('<u2').tobytes())
M8=[(0,0,W,H,11,44),(0,0,W,H,11,27),(0,0,W,H,9,14)]
open('maos2_meta.txt','w').write(repr((M2,M4,M8)))
print(M2,M4,M8)
