import json,re,wave,numpy as np
CH=json.load(open("/tmp/s/chunks_spec.json"))
w=wave.open("/tmp/w/src16k.wav");A=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
HOP=160
env=np.array([np.sqrt(np.mean(A[i:i+320]**2)) for i in range(0,len(A)-320,HOP)])
NUM={"5425":11,"11":5,"304":4,"16":4,"956":9,"1356":8,"3617":10,"5425,92":19,"300":2,"3600":7,"430":6,"65":5,"12%":6,"32%":7,"10%":5,"2026":9,"31":7,"zł":2,"11 304":9,"16 956":13}
def syl(x):
    if x in NUM:return NUM[x]
    if re.search(r"\d",x):return 4
    x=x.lower();x=re.sub(r"i(?=[aeiouyąęó])","",x)
    n=len(re.findall(r"[aeiouyąęó]",x));return max(1,n)
out=[]
for a,b,t in CH:
    toks=re.findall(r"\d+(?: \d{3})+(?:,\d+)?|\S+",t)
    wt=np.array([syl(x)+0.6 for x in toks],float);cum=np.concatenate([[0],np.cumsum(wt)])/wt.sum()
    bounds=[a+(b-a)*c for c in cum]
    for k in range(1,len(toks)):
        t0=bounds[k];lo=int((t0-0.09)*100);hi=int((t0+0.09)*100)+1
        lo=max(lo,int((a+0.05)*100));hi=min(hi,int((b-0.05)*100))
        if hi>lo:
            seg=env[lo:hi];bounds[k]=(lo+int(np.argmin(seg)))/100
    for k,x in enumerate(toks):
        s,e=bounds[k],bounds[k+1]
        if e-s<0.06:e=s+0.06
        out.append([round(s,3),round(e,3),x])
json.dump(out,open("/tmp/s/words_aligned.json","w"),ensure_ascii=False)
print(len(out))
