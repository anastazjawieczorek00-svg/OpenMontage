#!/usr/bin/env python3
"""
cut.py - KROK 2: dynamiczne ciecie nagrania Patrycji (bez pauz, zoom co ~0.9 s, 1.1x, korekta koloru).

usage:
  python cut.py SRC.mov words.json OUT_DIR [--exclude exclude.json] [--speed 1.1] [--shot 0.9]

words.json   = [[start, end, "slowo"], ...] z tr.py (czasy w nagraniu ZRODLOWYM)
exclude.json = [[start, end, "powod"], ...] fragmenty do wyciecia (zerkniecia w notatki, dygresje,
               zdania spowalniajace, powtorzone/zle duble). Czasy w nagraniu zrodlowym.

Wynik w OUT_DIR:
  main.mov        - pociety film 1080x1920 30 fps z dzwiekiem (to jest "nagranie A"; maska z niego = "nagranie B")
  words2.json     - slowa z czasami PRZELICZONYMI na os czasu gotowej rolki (do napisow)
  cut_plan.json   - lista ujec: zrodlo od-do, wyjscie od-do, zoom, przesuniecie (do kontroli qc.py)
"""
import json, math, subprocess, sys, argparse, os

FPS = 30
GAP_MAX = 0.15          # pauza dluzsza niz to = ciecie
PAD_IN = 0.04           # zapas przed pierwszym slowem (s, zrodlo)
PAD_OUT = 0.10          # zapas po ostatnim slowie ujecia - nigdy nie ucinamy koncowki slowa
TAIL_OUT = 0.30         # koniec rolki: 0.3 s po ostatnim slowie (czas WYJSCIOWY)
ZOOMS = [1.0, 1.2, 1.38, 1.08, 1.28, 1.48]
SHIFT = [0, 50, -60, 0, -45, 70]   # przesuniecie w bok w px (kanwa 1080)
# KOREKTA KOLORU (02.12.2026): Ekspozycja -2, Kontrast +2, Czernie -2 - nic wiecej
# UWAGA (07.12.2026): 'curves' liczy w RGB i przesuwalo barwy ku czerwieni - czernie podnosimy tylko na luminancji (lutyuv), chroma nietknieta
COLOR = "eq=brightness=-0.012:contrast=1.02,lutyuv=y='if(lt(val\\,0.06*maxval)\\,val*0.8333\\,0.05*maxval+(val-0.06*maxval)*1.0106)'"

def fl(t): return math.floor(t * FPS) / FPS
def ce(t): return math.ceil(t * FPS) / FPS

def probe(src):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", src]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd: rot = int(sd["rotation"])
    w, h = int(v["width"]), int(v["height"])
    if abs(rot) in (90, 270): w, h = h, w
    return w, h, float(j["format"]["duration"]), v.get("color_transfer", "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("words"); ap.add_argument("out")
    ap.add_argument("--exclude", default=None)
    ap.add_argument("--speed", type=float, default=1.1)
    ap.add_argument("--shot", type=float, default=0.9, help="co ile sekund (wyjscie) zmiana kadru")
    ap.add_argument("--no-zoom", action="store_true", help="bez zoomu w main.mov (styl MAGAZINE - zoom robi compose)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    W, H, DUR, trc = probe(a.src)
    if trc in ("arib-std-b67", "smpte2084"):
        print("UWAGA: nagranie HDR (" + trc + ") - dodaj tone-mapping do bt709 przed cieciem.", file=sys.stderr)

    words = [w for w in json.load(open(a.words)) if w[1] > w[0]]
    excl = json.load(open(a.exclude)) if a.exclude else []
    inside = lambda w: any(w[0] < e[1] and w[1] > e[0] for e in excl)
    words = [w for w in words if not inside(w)]
    if not words: sys.exit("brak slow po wykluczeniach")

    # 1) zlep slowa w frazy: przerwa > GAP_MAX albo granica wykluczenia = ciecie
    phrases = [[words[0][0], words[0][1]]]
    for p, w in zip(words, words[1:]):
        crosses = any(p[1] <= e[0] and w[0] >= e[1] - 1e-6 for e in excl)
        if w[0] - p[1] > GAP_MAX or crosses: phrases.append([w[0], w[1]])
        else: phrases[-1][1] = w[1]

    # 2) granice na siatce klatek, z zapasem, bez nakladania (ciaglosc: zrodlo zawsze do przodu)
    segs = []
    for i, (s, e) in enumerate(phrases):
        s2 = fl(max(0, s - PAD_IN))
        last = i == len(phrases) - 1
        e2 = ce(e + (TAIL_OUT * a.speed if last else PAD_OUT))
        if not last: e2 = max(ce(e), min(e2, fl(phrases[i + 1][0] - PAD_IN)))
        e2 = min(e2, fl(DUR))
        if segs and s2 < segs[-1][1]: s2 = segs[-1][1]      # nigdy nie cofamy nagrania
        if e2 - s2 >= 2 / FPS: segs.append([round(s2, 4), round(e2, 4)])

    # 3) podzial na ujecia ~shot s (wyjscie) -> zmiana zoomu; zoom zmienia sie tez na kazdym cieciu
    step_src = a.shot * a.speed
    shots, zi = [], 0
    for s, e in segs:
        n = max(1, round((e - s) / step_src))
        edges = [s] + [fl(s + (e - s) * k / n) for k in range(1, n)] + [e]
        for k in range(n):
            if edges[k + 1] - edges[k] >= 2 / FPS:
                shots.append({"src": [edges[k], edges[k + 1]], "zoom": 1.0 if a.no_zoom else ZOOMS[zi % 6],
                              "shift": 0 if a.no_zoom else SHIFT[zi % 6]}); zi += 1

    # 4) (low-memory) etap 1: kazde ujecie osobno do pliku, etap 2: concat + predkosc + kolor
    from concurrent.futures import ThreadPoolExecutor
    tmp = os.path.join(a.out, "segs"); os.makedirs(tmp, exist_ok=True)
    sc = max(1080 / W, 1920 / H)
    def one(i):
        s0, e0 = shots[i]["src"]; out = os.path.join(tmp, f"s{i:03d}.mkv")
        if os.path.exists(out): return
        vf = f"scale={math.ceil(W*sc/2)*2}:{math.ceil(H*sc/2)*2}:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p"
        af = f"afade=t=in:d=0.008,afade=t=out:st={max(0,e0-s0-0.008):.3f}:d=0.008,aresample=48000"
        subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss",f"{s0:.4f}","-i",a.src,"-t",f"{e0-s0:.4f}","-vf",vf,"-af",af,
            "-r","30","-c:v","ffv1","-level","3","-c:a","pcm_s16le",out],check=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(one, range(len(shots))))
    lst = os.path.join(a.out, "segs.txt")
    open(lst, "w").write("".join(f"file 'segs/s{i:03d}.mkv'\n" for i in range(len(shots))))
    vf = f"setpts=PTS/{a.speed},fps={FPS},{COLOR},format=yuv420p"
    af = f"atempo={a.speed},loudnorm=I=-14:TP=-1.0:LRA=9,aresample=48000"
    subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-f","concat","-safe","0","-i",lst,"-vf",vf,"-af",af,
        "-c:v","prores_ks","-profile:v","3","-pix_fmt","yuv422p10le","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
        "-c:a","aac","-b:a","192k",os.path.join(a.out,"main.mov")],check=True)

    # 5) przelicz slowa na os czasu rolki
    t_out, plan, w2 = 0.0, [], []
    for sh in shots:
        s, e = sh["src"]; d = (e - s) / a.speed
        plan.append({"src": [s, e], "out": [round(t_out, 4), round(t_out + d, 4)], "zoom": sh["zoom"], "shift": sh["shift"]})
        for w in words:
            mid = (w[0] + w[1]) / 2
            if s <= mid < e:
                w2.append([round(t_out + (max(w[0], s) - s) / a.speed, 3), round(t_out + (min(w[1], e) - s) / a.speed, 3), w[2]])
        t_out += d
    json.dump(w2, open(os.path.join(a.out, "words2.json"), "w"), ensure_ascii=False)
    json.dump({"speed": a.speed, "fps": FPS, "duration": round(t_out, 3), "shots": plan,
               "last_word_end": w2[-1][1] if w2 else None}, open(os.path.join(a.out, "cut_plan.json"), "w"), indent=1)
    print(f"OK: {len(shots)} ujec, {t_out:.2f} s, slow {len(w2)}/{len(words)}")

if __name__ == "__main__":
    main()
