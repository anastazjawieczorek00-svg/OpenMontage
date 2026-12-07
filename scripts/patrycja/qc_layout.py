# sprawdza, czy KAZDA klatka wideo ma uklad zgodny z layouts.json (sygnatury obszarow strony) - wykrywa 1-klatkowe przebitki
import cv2,numpy as np,json,sys
fin,lj=sys.argv[1],sys.argv[2]
blocks=json.load(open(lj))
N=0
def lay_at(fr):
    t=(fr+0.5)/30
    for b in blocks:
        if b['t0']-1e-6<=t<b['t1']: return b['layout']
    return blocks[-1]['layout']
REG={'L':(0,420,40,1600),'B':(560,1300,1000,1700),'T':(300,60,780,160),'M':(540,1730,1000,1800),'S':(0,1100,1080,1500)}
def feat(g):
    f=[]
    for k,(x0,y0,x1,y1) in REG.items():
        r=g[y0:y1,x0:x1]; f+= [r.mean(),r.std()]
    return np.array(f)
cap=cv2.VideoCapture(fin); F=[];E=[]; i=0
while True:
    ok,fr=cap.read()
    if not ok:break
    g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY); F.append(feat(g)); E.append(lay_at(i)); i+=1
F=np.array(F); E=np.array(E)
# centroidy z klatek wewnatrz blokow (>=3 klatki od granicy)
inner=np.ones(len(E),bool)
for i in range(len(E)):
    for d in (-3,-2,-1,1,2,3):
        j=i+d
        if 0<=j<len(E) and E[j]!=E[i]: inner[i]=False
cent={l:F[(E==l)&inner] for l in set(E)}
bad=[]
for i in range(len(E)):
    if inner[i]: continue
    # klatka przy granicy: najblizszy uklad wg kNN
    best=min(cent,key=lambda l: np.sort(np.linalg.norm(cent[l]-F[i],axis=1))[:5].mean())
    if best!=E[i]: bad.append((i,round(i/30,3),E[i],best))
print('klatek',len(E),'granicznych niezgodnych:',bad)
