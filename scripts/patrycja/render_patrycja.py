#!/usr/bin/env python3
"""
render_patrycja.py - KROK 5: renderuje warstwy graficzne (PNG z przezroczystoscia, 30 fps) z plan.json.

usage: python render_patrycja.py WORK_DIR
WORK_DIR musi zawierac: main.mov, words2.json, cut_plan.json, faces.json (prep_patrycja.py faces), plan.json
styl: MAGAZINE (szablon overlay_magazine.html)
Wynik: page.png, layouts.json (uklady kadru w czasie), back/, front/, sfx.json, plan_qc.json, report.json
Jesli sa OSTRZEZENIA - popraw plan.json, usun WORK/back i WORK/front, uruchom ponownie.
Sloop: pole "sloop" to teraz SLOWO renderowane lokalnym fontem SloopScript (bez PNG z Canvy).
"""
import sys, os, json, pathlib
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layouts as LY

W = os.path.abspath(sys.argv[1]); HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
plan = json.load(open(f"{W}/plan.json")); cp = json.load(open(f"{W}/cut_plan.json"))
plan["style"] = style = "magazine"
words = json.load(open(f"{W}/words2.json"))
faces_raw = json.load(open(f"{W}/faces.json")) if os.path.exists(f"{W}/faces.json") else []
DUR = cp["duration"]; N = round(DUR * 30)
faces, last = [], [340, 420, 400, 520]
for i in range(N):
    f = faces_raw[i] if i < len(faces_raw) else None
    last = f or last; faces.append(last)
blocks = LY.timeline(cp, plan)
json.dump(blocks, open(f"{W}/layouts.json", "w"), indent=1)
FR = []
for i in range(N):
    inf = LY.frame_info(i, blocks, plan, faces)
    FR.append([inf["layout"], inf["face"]])

def absfile(p):
    """sciezka pliku -> file:// URI. Szuka w WORK, potem w repo, potem jako sciezka absolutna."""
    if not p: return p
    cands = []
    if os.path.isabs(p): cands.append(p)
    else:
        cands += [os.path.join(W, p), os.path.join(REPO, p)]
    for q in cands:
        if os.path.exists(q): return pathlib.Path(q).as_uri()
    sys.exit(f"BRAK PLIKU: {p} (szukano w {cands})")

# SloopScript NIE MA: a e s c z z n (polskie ogonki) a "l" z kreska wyglada jak "t" -> takie slowo Sloop odrzucamy.
_bad = [(h.get("sloop"), sorted(set(c for c in h["sloop"].lower() if c in "ąęśćźżńł")))
        for h in plan.get("headers", []) if h.get("sloop") and any(c in "ąęśćźżńł" for c in h["sloop"].lower())]
if _bad:
    sys.exit("SLOOP: font nie ma polskich znakow, wybierz inne slowo Sloop (bez ą ę ś ć ź ż ń ł): " + str(_bad))

# sloop zostaje slowem - overlay_magazine.html sam renderuje je fontem SloopScript.
for s in plan.get("stickers", []):
    if s.get("file"): s["file"] = absfile(s["file"])

insta_file = plan.get("insta_sticker", "assets/insta_patrycja.png")
plan["insta_sticker"] = absfile(insta_file)

tpl = pathlib.Path(f"{HERE}/overlay_{style}.html").as_uri()
init = lambda layer, fr: (f"window.PLAN={json.dumps(plan, ensure_ascii=False)};window.WORDS={json.dumps(words, ensure_ascii=False)};"
                          f"window.FR={json.dumps(fr)};window.LAYER='{layer}';window.DUR={DUR};")

def launch(p):
    try:
        return p.chromium.launch()
    except Exception:
        return p.chromium.launch(channel="chrome")

report = {"warnings": []}
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.add_init_script(init("page", []))
    pg.goto(tpl); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.evaluate("render(0)"); pg.screenshot(path=f"{W}/page.png"); pg.close()
    for layer in ("back", "front"):
        out = f"{W}/{layer}"; os.makedirs(out, exist_ok=True)
        pg = b.new_page(viewport={"width": 1080, "height": 1920}); pg.add_init_script(init(layer, FR))
        pg.goto(tpl); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(800)
        for fr in range(N):
            fn = f"{out}/o_{fr:05d}.png"
            if os.path.exists(fn): continue
            pg.evaluate(f"render({(fr + 0.5)/30})"); pg.screenshot(path=fn, omit_background=True)
        r = pg.evaluate("REPORT()")
        report["captions"] = r["captions"]; report["sfx"] = r["sfx"]; report["warnings"] += r["warnings"]
        pg.close()
    b.close()
json.dump(report["sfx"], open(f"{W}/sfx.json", "w"))
qcplan = dict(plan); qcplan["captions"] = report["captions"]
json.dump(qcplan, open(f"{W}/plan_qc.json", "w"), ensure_ascii=False, indent=1)
json.dump(report, open(f"{W}/report.json", "w"), ensure_ascii=False, indent=1)
w = sorted(set(report["warnings"]))
print(f"OK [{style}]: {N} klatek, ukladow {len(blocks)} ({', '.join(x['layout'] for x in blocks)}), napisow {len(report['captions'])}")
if w:
    print("OSTRZEZENIA (popraw plan.json):"); [print(" -", x) for x in w[:40]]; sys.exit(2)
