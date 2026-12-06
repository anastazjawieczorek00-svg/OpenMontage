import wave,numpy as np,json
f=wave.open('/mnt/user-data/uploads/CLAUDE/_work_richual3/raw.wav');sr=16000
a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
h=320 # 20ms
r=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'))[::h]
db=20*np.log10(r+1e-9)
print('floor',np.percentile(db,10),'p50',np.percentile(db,50),'p90',np.percentile(db,90))
W=[(66.75,72.8),(100.55,111.5),(128.51,134.62),(136.35,140.98),(154.95,161.69),(163.13,168.87),(180.49,189.32),(203.47,210.9),(214.54,223.23),(231.81,244.06),(252.95,262.81),(270.94,275.81),(281.16,283.52),(291.28,298.15),(307.15,315.27)]
thr=np.percentile(db,10)+9
out={}
for s,e in W:
    i0,i1=int(s*50),int(e*50);v=db[i0:i1]>thr
    runs=[];st=None
    for i,x in enumerate(v):
        if x and st is None: st=i
        if not x and st is not None:
            runs.append([st,i]);st=None
    if st is not None: runs.append([st,len(v)])
    m=[]
    for r_ in runs:
        if m and (r_[0]-m[-1][1])<9: m[-1][1]=r_[1]   # gaps <0.18s merged
        else: m.append(r_)
    m=[r_ for r_ in m if r_[1]-r_[0]>=6]
    out[f'{s}-{e}']=[(round(s+x[0]/50,2),round(s+x[1]/50,2)) for x in m]
    print(s,e,out[f'{s}-{e}'])
json.dump(out,open('runs.json','w'))
