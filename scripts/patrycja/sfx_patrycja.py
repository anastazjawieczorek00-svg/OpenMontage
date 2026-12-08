#!/usr/bin/env python3
"""
sfx_patrycja.py - efekty dzwiekowe Patrycji i Any (BEZ muzyki w tle).
usage: python sfx_patrycja.py sfx.json out.wav total_sec
sfx.json: [[t, rodzaj, glosnosc], ...]
rodzaje: key (klawiatura), pop, cash (kasa), ding, whoosh, swish, follow (chime subskrypcji IG)
glosnosc jak w CapCut: 0.21 = 21%. Jezeli w folderze sfx/ leza pliki <rodzaj>.wav
(np. z biblioteki CapCut / elementow do montazu) - zostana uzyte zamiast syntetycznych.
"""
import json, sys, wave, os
import numpy as np
SR = 48000; rng = np.random.default_rng(7)
def env(n, a=.002, d=.05):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same") if k > 1 else x
def key():   # suchy klik klawisza maszyny
    n = int(SR * .06); t = np.arange(n) / SR
    return (lp(rng.standard_normal(n), 2) * .6 + np.sin(2*np.pi*2400*t) * .25) * env(n, .0004, .012)
def pop():   # miekki "blob" pop
    n = int(SR * .12); t = np.arange(n) / SR; f = 900 - 600 * t / t[-1]
    return np.sin(2*np.pi*np.cumsum(f)/SR) * env(n, .002, .035)
def cash():  # cicha kasa: dzwonek + brzek
    n = int(SR * .5); t = np.arange(n) / SR
    return (np.sin(2*np.pi*2093*t) + .5*np.sin(2*np.pi*3136*t)) * env(n, .002, .15) * .6 + lp(rng.standard_normal(n), 3) * env(n, .001, .02) * .3
def ding():
    n = int(SR * .7); t = np.arange(n) / SR
    return (np.sin(2*np.pi*1568*t) + .4*np.sin(2*np.pi*3136*t)) * env(n, .003, .25)
def whoosh():  # miekkie "swhoosh" - szum z przesuwajacym sie pasmem (jak "air" w sfx2.py)
    n = int(SR * .45); t = np.arange(n) / SR
    f = 280 + 1700 * (t / t[-1])                      # pasmo wedrujace w gore
    x = rng.standard_normal(n) * (0.55 + 0.45 * np.sin(2*np.pi*np.cumsum(f)/SR))
    e = np.minimum(1, t / .06) * np.exp(-np.maximum(0, t - .10) / .13)
    return lp(x, 9) * e
def swish():  # krotszy, wyzszy "swish"
    n = int(SR * .26); t = np.arange(n) / SR
    f = 700 + 2600 * (t / t[-1])
    x = rng.standard_normal(n) * (0.6 + 0.4 * np.sin(2*np.pi*np.cumsum(f)/SR))
    return lp(x, 5) * env(n, .004, .06)
def _tone(f, dur, d, amp=1.0):
    n = int(SR * dur); t = np.arange(n) / SR
    return amp * np.sin(2*np.pi*f*t) * np.exp(-t / d)
def follow():  # czysty, miekki dwutonowy chime/klik subskrypcji IG
    out = np.zeros(int(SR * .6))
    a = _tone(880.0, .30, .09, .55); b = _tone(1318.5, .42, .12, .65)
    out[:len(a)] += a
    i = int(SR * .09); out[i:i + len(b)] += b[:len(out) - i]
    return out
def boom():   # niski uderzajacy "hit" na wyrozniony wyraz (emocja)
    n = int(SR * .55); t = np.arange(n) / SR; f = 120 * np.exp(-t * 5) + 42
    x = np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t / .16)
    x[:int(SR*.012)] += lp(rng.standard_normal(int(SR*.012)), 3) * .8
    return x
def rise():   # krotki narastajacy szum tuz przed wyrazem
    n = int(SR * .4); t = np.arange(n) / SR
    f = 400 + 3200 * (t / t[-1]) ** 2
    x = rng.standard_normal(n) * (0.6 + 0.4 * np.sin(2*np.pi*np.cumsum(f)/SR))
    return lp(x, 4) * (t / t[-1]) ** 2.2 * np.minimum(1, (t[-1] - t) / .02 + 0)
GEN = {"boom": boom, "rise": rise, "key": key, "pop": pop, "cash": cash, "ding": ding, "type": key, "tap": key, "click": pop,
       "whoosh": whoosh, "swish": swish, "air": whoosh, "follow": follow}
def load(kind):
    p = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "sfx", kind + ".wav")
    if not os.path.exists(p): return None
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    if w.getframerate() != SR: x = np.interp(np.arange(0, len(x), w.getframerate() / SR), np.arange(len(x)), x)
    return x
ev = json.load(open(sys.argv[1])); total = float(sys.argv[3]); n = int(SR * total); out = np.zeros(n)
cache = {}
for t, k, v in ev:
    if k not in cache:
        s = load(k); s = s if s is not None else GEN.get(k, pop)()
        cache[k] = s / (np.abs(s).max() or 1)          # kazdy dzwiek znormalizowany do 1
    s = cache[k] * v * 0.6                             # 0.21 -> szczyt ok. -18 dBFS: slyszalne, ciszej niz glos
    i = int(t * SR)
    if i >= n: continue
    e = min(n, i + len(s)); out[i:e] += s[:e - i]
pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
w = wave.open(sys.argv[2], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print("ok", len(ev))
