import numpy as np
from PIL import Image
def rgb565(a):
    r=(a[:,:,0]>>3).astype(np.uint16); g=(a[:,:,1]>>2).astype(np.uint16); b=(a[:,:,2]>>3).astype(np.uint16)
    return (r<<11)|(g<<5)|b
def preenche(a,rect,misto=True):
    u0,v0,u1,v1=rect
    src=a.copy().astype(float)
    for y in range(v0,v1+1):
        for x in range(u0,u1+1):
            th=(x-u0+1)/(u1-u0+2); tv=(y-v0+1)/(v1-v0+2)
            h=src[y,u0-1]*(1-th)+src[y,u1+1]*th
            v=src[v0-1,x]*(1-tv)+src[v1+1,x]*tv
            a[y,x]=((h+v)*0.5 if misto else h).astype(np.uint8)
EYES={0:[(35,49,57,75),(67,49,89,75)],1:[(38,49,60,74),(71,51,92,76)],3:[(31,48,60,77),(65,48,93,77)]}
MOUTH={3:[(52,76,76,89)],5:[(52,76,79,89)]}
placas=[]
for k in (0,1,3,5):
    a=np.asarray(Image.open(f'q{k}_orig.png').convert('RGB')).copy()
    for r in EYES.get(k,[]): preenche(a,r)
    for r in MOUTH.get(k,[]): preenche(a,r,False)
    Image.fromarray(a).save(f'q{k}_placa.png')
    open(f'p{k}.bin','wb').write(rgb565(a).astype('<u2').tobytes())
o=Image.new('RGB',(128*4*3,120*3))
for i,k in enumerate((0,1,3,5)): o.paste(Image.open(f'q{k}_placa.png').resize((384,360),Image.NEAREST),(i*384,0))
o.save('placas.png')
