import json,wave,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FPS=30;SP=1.1
f=wave.open('/mnt/user-data/uploads/CLAUDE/_work_richual3/raw.wav');a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
h=160;r=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'))[::h];db=20*np.log10(r+1e-9)  # 10ms frames
fi=wave.open('/home/claude/work/intro16.wav');ai=np.frombuffer(fi.readframes(fi.getnframes()),np.int16).astype(np.float32)/32768
ri=np.sqrt(np.convolve(ai**2,np.ones(h)/h,'same'))[::h];dbi=20*np.log10(ri+1e-9)
def q(x): return round(x*FPS)/FPS
G=[
 (0,[(68.18,71.35,"Jeśli jutro kopnąłbyś w kalendarz, to czy *twoi bliscy* wiedzieliby,"),(71.66,72.81,"co masz i gdzie masz?")]),
 ('I',[(0.60,11.30,"Cześć, jestem Ana i jestem doradczynią finansową, a to już kolejna rolka z cyklu *Richual*, gdzie wspólnie robimy jedną małą rzecz, która zbliża nas do bezpieczeństwa finansowego. Zaobserwuj, żeby nie przegapić kolejnej.")]),
 (1,[(128.51,130.22,"Dziś zabieramy się za *spis majątku*,")]),
 (3,[(180.49,181.67,"mi w tym pomoże"),(182.19,185.43,"*interaktywny szablon* spisu majątku, który stworzyłam"),(185.67,188.22,"i który jest również do pobrania u mnie na profilu"),(188.70,189.38,"w linku.")]),
 (4,[(199.04,200.16,"i wypisuję tutaj:"),(205.76,207.04,"W jakich *bankach* mam konta?"),(207.57,208.06,"Czy mam"),(208.25,210.19,"*polisę na życie*, a jeżeli tak,"),(210.47,210.93,"to gdzie?")]),
 (5,[(214.54,217.16,"*Kontakt* do mojego doradcy finansowego,"),(217.62,218.10,"który"),(218.99,223.25,"pomógłby moim bliskim z otrzymaniem świadczenia, gdyby coś mi się stało.")]),
 (6,[(256.35,260.15,"Całość warto jest *wydrukować* i włożyć do teczki, która będzie miała"),(260.64,261.78,"kolor rzucający się w oczy,"),(261.99,262.85,"np. *czerwony.*")]),
 (7,[(270.94,271.99,"Gdy już to zrobisz,"),(272.47,274.37,"powiedz swoim bliskim, że w ogóle"),(274.60,275.84,"zrobiłeś coś takiego"),(281.16,282.44,"i gdzie to będziesz trzymać"),(282.67,283.53,"tak w razie czego.")]),
 (8,[(307.15,307.67,"Gotowe."),(308.07,310.60,"Kartę, którą wypełniałam, znajdziesz w linku w bio."),(311.27,312.28,"Jest do pobrania"),(312.55,313.07,"*bezpłatnie.*")]),
]
LEAD,TAIL,GAP,THR=0.04,0.055,0.06,-50
clips=[];caps=[];t=0.0;IT0=0;ilast=0
for g,rs in G:
    if g=='I': IT0=t
    for s,e,txt in rs:
        D=dbi if g=='I' else db
        i0=max(0,int((s-0.10)*100));i1=int((e+0.12)*100);v=D[i0:i1]>THR
        runs=[];st=None
        for i,x in enumerate(v):
            if x and st is None: st=i
            if (not x) and st is not None: runs.append([st,i]);st=None
        if st is not None: runs.append([st,len(v)])
        m=[]
        for r_ in runs:
            if m and (r_[0]-m[-1][1])<GAP*100: m[-1][1]=r_[1]
            else: m.append(r_)
        m=[x for x in m if x[1]-x[0]>=4]
        sub=[((i0+x[0])/100-LEAD,(i0+x[1])/100+TAIL) for x in m]
        # merge overlapping pads
        mm=[]
        for u in sub:
            if mm and u[0]<=mm[-1][1]: mm[-1]=(mm[-1][0],max(mm[-1][1],u[1]))
            else: mm.append(u)
        c0=t;ci0=len(clips)
        for u0,u1 in mm:
            d=max(q(u1-u0),1/FPS);clips.append(dict(ss=round(u0,3),d=round(d,4),t0=t,g=g,intro=(g=='I'),vss=round((100.0+(t-IT0)) if g=='I' else u0,3)));ilast=t+d;t+=d
        caps.append(dict(text=txt,t0=c0+LEAD*0.9,t1=t,g=g,ci=(ci0,len(clips))))
# continuity
for x,y in zip(caps,caps[1:]):
    if y['t0']-x['t1']<0.5: x['t1']=y['t0']
tot=t
fm=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',46);fm.set_variation_by_name('Bold')
YEL=(255,240,164,255);WH=(255,255,255,255)
def parse(s):
    out=[];hl=False
    for part in s.split('*'):
        toks=part.split(' ')
        for j,w in enumerate(toks):
            if not w: continue
            if j==0 and part[:1] not in (' ','') and out and out[-1][1]!=hl and w[0] in ',.;:?!':
                out[-1]=(out[-1][0]+w,out[-1][1])
            elif j==0 and part[:1] not in (' ','') and out and w[0] in ',.;:?!':
                out[-1]=(out[-1][0]+w,out[-1][1])
            else: out.append((w,hl))
        hl=not hl
    return out
def chunk(words):
    out=[];cur=[]
    for w in words:
        cur.append(w)
        if len(' '.join(x[0] for x in cur))>=19: out.append(cur);cur=[]
    if cur: out.append(cur)
    if len(out)>1 and len(' '.join(x[0] for x in out[-1]))<10: last=out.pop();out[-1]+=last
    return out
def band(path,ws,y):
    W,H=1080,460;txt=' '.join(x[0] for x in ws)
    d0=ImageDraw.Draw(Image.new('RGBA',(10,10)));tw=d0.textlength(txt,font=fm);x0=(W-tw)/2
    base=Image.new('RGBA',(W,H),(0,0,0,0));sh=Image.new('RGBA',(W,H),(0,0,0,0));sd=ImageDraw.Draw(sh);bd=ImageDraw.Draw(base)
    x=x0;sp=d0.textlength(' ',font=fm)
    for w,hl in ws:
        sd.text((x,y+4),w,font=fm,fill=(0,0,0,120));bd.text((x,y),w,font=fm,fill=YEL if hl else WH);x+=d0.textlength(w,font=fm)+sp
    sh=sh.filter(ImageFilter.GaussianBlur(6));Image.alpha_composite(sh,base).save(path);return tw
# phone span = from first cap of group 3 (second run onward) to end of group 5
ph0=[c for c in caps if c['g']==3][1]['t0'];ph1=[c for c in caps if c['g']==5][-1]['t1']
# chunks
chs=[]
for c in caps:
    for ws in chunk(parse(c['text'])): chs.append(dict(ws=ws,c=c))
# timing per chunk: syllable-proportional, snapped to energy dips
import re
def syl(txt): return max(1,len(re.findall('[aąeęioóuyAĄEĘIOÓUY]',txt)))
def snap(tc,c):
    # tc in concat time; snap to clip boundary within .25s, else local dip in source
    best=None
    for ci in range(c['ci'][0],c['ci'][1]):
        cl=clips[ci]
        if abs(cl['t0']-tc)<0.25 and (best is None or abs(cl['t0']-tc)<abs(best-tc)): best=cl['t0']+LEAD*0.9
    if best is not None: return best
    for ci in range(c['ci'][0],c['ci'][1]):
        cl=clips[ci]
        if cl['t0']<=tc<cl['t0']+cl['d']:
            src=cl['ss']+(tc-cl['t0']);i=int(src*100);w=(dbi if cl['intro'] else db)[max(0,i-20):i+20];i=max(i,20);j=int(np.argmin(w))
            return max(cl['t0'],min(cl['t0']+cl['d'],cl['t0']+(src-cl['ss'])+(j-20)/100+0.03))
    return tc
out=[];byc={}
for ch in chs: byc.setdefault(id(ch['c']),[]).append(ch)
for c in caps:
    lst=byc[id(c)];sy=[syl(' '.join(x[0] for x in ch['ws'])) for ch in lst];T=sum(sy)
    # speech start/end of the caption
    a0=clips[c['ci'][0]]['t0']+LEAD*0.9;b0=c['t1']
    cum=0;starts=[]
    for k_,ch in enumerate(lst):
        tc=a0+(b0-a0)*cum/T
        starts.append(a0 if k_==0 else snap(tc,c));cum+=sy[k_]
    for k_,ch in enumerate(lst):
        e_=starts[k_+1] if k_+1<len(lst) else b0
        out.append(dict(ws=ch['ws'],t0=starts[k_],t1=e_,g=c['g']))
for i in range(len(out)-1):
    if out[i+1]['t0']-out[i]['t1']<0.5: out[i]['t1']=out[i+1]['t0']
# phone chunks: those with t0 in [ph0,ph1); beat every 5th chunk -> face only
pidx=[i for i,x in enumerate(out) if ph0-1e-6<=x['t0']<ph1-1e-6]
wins=[];vis={}
for n_,i in enumerate(pidx):
    vis[i]=(n_%5!=4)
# phone windows merge consecutive visible chunks
for i in pidx:
    if vis[i]:
        a_,b_=out[i]['t0'],out[i]['t1']
        if wins and abs(wins[-1][1]-a_)<1e-6: wins[-1][1]=b_
        else: wins.append([a_,b_])
if wins and wins[-1][1]<ph1: pass
for n_,x in enumerate(out):
    inph=n_ in vis and vis[n_]
    p=f'pk8/b{n_:02d}.png';w=band(p,x['ws'],(1365 if inph else 1160)-1100)
    if w>800: print('WIDE')
    x['png']=p;del x['ws']
P=sum(b-a for a,b in wins)/SP
iw=[c['t0'] for c in clips if c['intro']][0],max(c['t0']+c['d'] for c in clips if c['intro'])
json.dump(dict(iwin=iw,clips=clips,caps=out,phone=[ph0,ph1],wins=wins,tot=tot,P=P,SP=SP),open('pk8/plan.json','w'),indent=1)
print(len(clips),'clips',round(tot,2),'->',round(tot/SP+1,1),'s; wins',[[round(a/SP,1),round(b/SP,1)] for a,b in wins],len(out),'chunks')
