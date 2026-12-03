#!/usr/bin/env python3
"""
qc.py - KROK 7: kontrola liczbowa gotowej rolki + arkusz kontrolny dla Any.

usage: python qc.py OUT.mp4 cut_plan.json words2.json [plan.json]
Wynik: raport PASS/FAIL na stdout (wklej go Anie) + qc_sheet.jpg (16 klatek z calej rolki).
Rolki z jakimkolwiek FAIL nie oddajesz - poprawiasz i puszczasz qc.py jeszcze raz.
"""
import json, subprocess, sys, re, os
from urllib.parse import unquote

out, planf, wordsf = sys.argv[1], sys.argv[2], sys.argv[3]
ovl = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
P = json.load(open(planf)); W = json.load(open(wordsf))
res = []
def chk(name, ok, info=""): res.append(("PASS" if ok else "FAIL", name, info))

def is_file_ref(s):
    return isinstance(s, str) and (s.startswith("file://") or re.search(r"\.(png|jpe?g|webp)$", s, re.I))

j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", out]))
v = next(s for s in j["streams"] if s["codec_type"] == "video")
a = [s for s in j["streams"] if s["codec_type"] == "audio"]
dur = float(j["format"]["duration"])
chk("1080x1920", (v["width"], v["height"]) == (1080, 1920), f'{v["width"]}x{v["height"]}')
chk("30 fps", v["r_frame_rate"] in ("30/1", "30000/1000"), v["r_frame_rate"])
chk("H.264 + yuv420p", v["codec_name"] == "h264" and v.get("pix_fmt") == "yuv420p", f'{v["codec_name"]} {v.get("pix_fmt")}')
chk("jest dzwiek (AAC)", bool(a) and a[0]["codec_name"] == "aac")
chk("predkosc 1.1x", abs(P["speed"] - 1.1) < 1e-6, str(P["speed"]))

# ciaglosc: zrodlo zawsze do przodu, zero cofniec/powtorek
sh = P["shots"]; back = [(i, sh[i-1]["src"][1], sh[i]["src"][0]) for i in range(1, len(sh)) if sh[i]["src"][0] < sh[i-1]["src"][1] - 1e-4]
chk("brak cofniec nagrania po cieciu", not back, str(back[:3]))
lens = [s["out"][1] - s["out"][0] for s in sh]
chk("zmiana kadru srednio <= 1.0 s", sum(lens) / len(lens) <= 1.0, f"srednio {sum(lens)/len(lens):.2f} s, max {max(lens):.2f} s")
zs = [s["zoom"] for s in sh]; same = sum(1 for i in range(1, len(zs)) if zs[i] == zs[i-1])
if len(set(zs)) > 1: chk("sasiednie ujecia maja rozny zoom", same == 0, f"{same} powtorzen")
lj = os.path.join(os.path.dirname(os.path.abspath(planf)), "layouts.json")
if os.path.exists(lj):
    bl = json.load(open(lj)); lens_l = [b["t1"] - b["t0"] for b in bl]
    chk("uklad kadru zmienia sie (min. 3 zmiany, srednio <= 3.5 s)", len(bl) >= min(4, 1 + int(dur // 2.5)) and sum(lens_l)/len(lens_l) <= 3.5,
        f"{len(bl)} ukladow: " + ", ".join(b["layout"] for b in bl))

# koniec 0.3 s po ostatnim slowie
tail = dur - W[-1][1]
chk("koniec ~0.3 s po ostatnim slowie", 0.25 <= tail <= 0.40, f"{tail:.2f} s")

# pauzy > 0.15 s w glosie (bez koncowki)
if a:
    log = subprocess.run(["ffmpeg", "-nostdin", "-i", out, "-af", "silencedetect=noise=-38dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    gaps = [(s, e) for s, e in zip(st, en + [dur]) if s > 0.05 and s < W[-1][1] - 0.02]
    chk("brak pauz > 0.15 s", not gaps, str([(round(s, 2), round(e, 2)) for s, e in gaps[:5]]))
    ln = subprocess.run(["ffmpeg", "-nostdin", "-i", out, "-af", "loudnorm=I=-14:TP=-1:print_format=json", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    m = re.search(r'"input_i" : "(-?[\d.]+)"', ln); tp = re.search(r'"input_tp" : "(-?[\d.]+)"', ln)
    if m: chk("glosnosc -14 LUFS (+-1.5)", abs(float(m.group(1)) + 14) <= 1.5, f"{m.group(1)} LUFS, TP {tp.group(1) if tp else '?'}")

# napisy: kazde slowo pokryte
if ovl.get("captions"):
    cov = lambda w: any(c["t0"] <= (w[0]+w[1])/2 <= c["t1"] for c in ovl["captions"]) or \
                    any(b["t0"] <= (w[0]+w[1])/2 <= b["t1"] for b in ovl.get("quotes", []) + ovl.get("amounts", []))
    miss = [w[2] for w in W if not cov(w)]
    chk("kazde slowo ma napis", not miss, ", ".join(miss[:10]))
    caps = sorted(ovl["captions"], key=lambda c: c["t0"])
    big = sorted([[b["t0"], b["t1"]] for b in ovl.get("quotes", []) + ovl.get("amounts", [])])
    merged = []
    for b in big:                                   # sasiadujace cytaty/kwoty (przerwa < 0.25 s) = jeden blok
        if merged and b[0] - merged[-1][1] < 0.25: merged[-1][1] = max(merged[-1][1], b[1])
        else: merged.append(list(b))
    holes = [(round(x["t1"], 2), round(y["t0"], 2)) for x, y in zip(caps, caps[1:])
             if y["t0"] - x["t1"] > 0.05 and not any(b[0] <= x["t1"] + 0.03 and b[1] >= y["t0"] - 0.03 for b in merged)]
    chk("napisy bez przerw (luka <= 0.05 s)", not holes, str(holes[:5]))
if ovl:
    n_hl = len(ovl.get("highlights", [])) + len(ovl.get("quotes", []))
    chk("wyroznienia + cytaty oszczednie (<= 4)", n_hl <= 4, str(n_hl))
    chk("brak duzych slow Impact", not ovl.get("bigwords"), "usun bigwords z plan.json")
    n_st = len(ovl.get("stickers", []))
    chk("naklejki 4-6", 4 <= n_st <= 6, str(n_st))
    txt = json.dumps(ovl, ensure_ascii=False)
    chk("brak dlugich myslnikow", "–" not in txt and "—" not in txt)
    bad = re.findall(r"\b(ty|twoj\w*|ci)\b", " ".join(c["text"] for c in ovl.get("captions", [])))
    chk("Ty/Twoje/Ci wielka litera", not bad, ", ".join(bad[:5]))
    for h in ovl.get("headers", []):
        # sloop to teraz slowo renderowane fontem SloopScript; sprawdzamy plik tylko dla starych referencji
        if is_file_ref(h.get("sloop")) and not os.path.exists(unquote(h["sloop"].replace("file://", ""))):
            chk("plik Sloop istnieje", False, h["sloop"])
    for s in ovl.get("stickers", []):
        if is_file_ref(s.get("file")) and not os.path.exists(unquote(s["file"].replace("file://", ""))):
            chk("plik naklejki istnieje", False, s["file"])
    if ovl.get("insta_sticker") and is_file_ref(ovl["insta_sticker"]) and not os.path.exists(unquote(ovl["insta_sticker"].replace("file://", ""))):
        chk("plik naklejki IG istnieje", False, ovl["insta_sticker"])

# arkusz kontrolny: 16 klatek
n = 16; ts = [dur * (i + .5) / n for i in range(n)]
sel = "+".join(f"eq(n\\,{int(t*30)})" for t in ts)
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", out, "-vf",
                f"select='{sel}',scale=270:480,tile=8x2", "-frames:v", "1", "-q:v", "3",
                os.path.join(os.path.dirname(os.path.abspath(out)), "qc_sheet.jpg")])

bad = [r for r in res if r[0] == "FAIL"]
for r in res: print(f"[{r[0]}] {r[1]}  {r[2]}")
print("\nWYNIK:", "WSZYSTKO OK" if not bad else f"{len(bad)} BLEDOW - popraw przed oddaniem")
sys.exit(1 if bad else 0)
