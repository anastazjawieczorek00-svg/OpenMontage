import wave,numpy as np,sherpa_onnx,json,sys
f=wave.open('/mnt/user-data/uploads/CLAUDE/_work_richual3/raw.wav');a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
h=160;r=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'))[::h];db=20*np.log10(r+1e-9)
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder='sherpa-onnx-whisper-small/small-encoder.int8.onnx',decoder='sherpa-onnx-whisper-small/small-decoder.int8.onnx',tokens='sherpa-onnx-whisper-small/small-tokens.txt',language='pl',task='transcribe',num_threads=2)
W=[(66,73.5),(126,142),(178,226),(250,265),(268,285),(305,318)]
out=[]
for s,e in W:
    v=db[int(s*100):int(e*100)]>-48;runs=[];st=None
    for i,x in enumerate(v):
        if x and st is None: st=i
        if (not x) and st is not None: runs.append([st,i]);st=None
    if st is not None: runs.append([st,len(v)])
    m=[]
    for q in runs:
        if m and q[0]-m[-1][1]<18: m[-1][1]=q[1]
        else: m.append(q)
    for q in m:
        if q[1]-q[0]<25: continue
        t0=s+q[0]/100;t1=s+q[1]/100
        x=a[int((t0-.15)*16000):int((t1+.15)*16000)]
        st_=rec.create_stream();st_.accept_waveform(16000,x);rec.decode_stream(st_)
        out.append((round(t0,2),round(t1,2),st_.result.text.strip()));print(out[-1],flush=True)
json.dump(out,open('fine.json','w'),ensure_ascii=False)
