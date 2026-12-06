import sherpa_onnx, wave, numpy as np, subprocess, re, json
w='/mnt/user-data/uploads/CLAUDE/_work_richual3/raw.wav'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder='sherpa-onnx-whisper-small/small-encoder.int8.onnx',decoder='sherpa-onnx-whisper-small/small-decoder.int8.onnx',tokens='sherpa-onnx-whisper-small/small-tokens.txt',language='pl',task='transcribe',num_threads=2)
f=wave.open(w);sr=f.getframerate();a=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
# silence segmentation
out=subprocess.run(['ffmpeg','-i',w,'-af','silencedetect=n=-35dB:d=0.35','-f','null','-'],capture_output=True,text=True).stderr
ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)];se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
dur=len(a)/sr
segs=[];t=0
for s,e in zip(ss,se):
    if s-t>0.3: segs.append((t,s))
    t=e
if dur-t>0.3: segs.append((t,dur))
# merge to <=25s
m=[]
for s,e in segs:
    if m and e-m[-1][0]<14 and s-m[-1][1]<1.0: m[-1]=(m[-1][0],e)
    else: m.append((s,e))
res=[]
for s,e in m:
    st=r.create_stream();st.accept_waveform(sr,a[int(s*sr):int(e*sr)]);r.decode_stream(st)
    res.append((round(s,2),round(e,2),st.result.text.strip()));print(res[-1],flush=True)
json.dump(res,open('tr.json','w'),ensure_ascii=False)
