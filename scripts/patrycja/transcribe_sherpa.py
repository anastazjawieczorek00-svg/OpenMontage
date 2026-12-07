#!/usr/bin/env python3
"""Kontrolna transkrypcja nagrania (sherpa-onnx whisper-turbo, po polsku) - do SPRAWDZENIA napisow.
Uzycie: python3 transcribe_sherpa.py main.mov
Model: pip install sherpa-onnx; curl -sL -o w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 && tar xjf w.tar.bz2
(ZMIENNA SHERPA_DIR = katalog modelu, domyslnie ./sherpa-onnx-whisper-turbo). Dziala tez w chmurze (GitHub nie jest blokowany).
Dzieli nagranie na ~8 s kawalki w pauzach (limit tokenow Whisper) i wypisuje tekst kazdego. Porownaj z words2.json:
formy rodzaju (byleś/byłaś), zjedzone lub dodane slowa."""
import sys, os, subprocess, wave, numpy as np, sherpa_onnx
src = sys.argv[1]; d = os.environ.get("SHERPA_DIR", "sherpa-onnx-whisper-turbo") + "/"
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", "/tmp/_a.wav"], check=True)
w = wave.open("/tmp/_a.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; dur = len(x) / 16000
r = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "turbo-encoder.int8.onnx", decoder=d + "turbo-decoder.int8.onnx",
                                               tokens=d + "turbo-tokens.txt", language="pl", task="transcribe", num_threads=4)
# ciecie w najcichszych miejscach okolo co 8 s
env = np.abs(x); hop = 1600; e = np.array([env[i:i + hop].mean() for i in range(0, len(x) - hop, hop)])
cuts = [0.0]
while dur - cuts[-1] > 10:
    lo = int((cuts[-1] + 6) * 10); hi = int((cuts[-1] + 10) * 10)
    cuts.append((lo + int(np.argmin(e[lo:hi]))) / 10)
cuts.append(dur)
for a, b in zip(cuts, cuts[1:]):
    s = r.create_stream(); s.set_option("max_tokens_per_second", "24")
    s.accept_waveform(16000, x[int(a * 16000):int(b * 16000)]); r.decode_stream(s)
    print(f"{a:5.1f}-{b:5.1f}: {s.result.text}")
