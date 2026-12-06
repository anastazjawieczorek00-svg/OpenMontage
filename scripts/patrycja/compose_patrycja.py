#!/usr/bin/env python3
"""
compose_patrycja.py - KROK 6: sklada rolke klatka po klatce (styl MAGAZINE).

usage: python compose_patrycja.py WORK_DIR OUT.mp4
Wymaga (z render_patrycja.py): page.png, layouts.json, back/, front/, sfx.json; oraz main.mov, faces.json, plan.json.
Kolejnosc warstw: strona (page.png + cienie kafelkow) -> nagranie w kafelkach ukladu -> back/ -> front/.
Dzwiek: glos z main.mov + sfx.wav (bez muzyki). Liczba klatek = liczba klatek main.mov (lip-sync).
"""
import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layouts as LY

W = os.path.abspath(sys.argv[1]); OUT = os.path.abspath(sys.argv[2])
here = os.path.dirname(os.path.abspath(__file__))
cp = json.load(open(f"{W}/cut_plan.json")); plan = json.load(open(f"{W}/plan.json"))
blocks = json.load(open(f"{W}/layouts.json"))
faces = json.load(open(f"{W}/faces.json"))
style = plan.get("style", "magazine"); L, _, _ = LY.styles(style)
DUR = cp["duration"]
subprocess.run([sys.executable, f"{here}/sfx_patrycja.py", f"{W}/sfx.json", f"{W}/sfx.wav", str(DUR + 1)], check=True)
nfr = int(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                                   "stream=nb_read_frames", "-of", "csv=p=0", f"{W}/main.mov"]).strip())
last = None; fx = []
for f in faces + [None] * max(0, nfr - len(faces)):
    last = f or last or [340, 420, 400, 520]; fx.append(last)

PAGE = Image.open(f"{W}/page.png").convert("RGB")
def mask_for(kind, w, h):
    m = Image.new("L", (w * 2, h * 2), 0); d = ImageDraw.Draw(m)
    if kind == "arch":
        r = w; d.rectangle((0, r, w * 2, h * 2), fill=255); d.ellipse((0, 0, w * 2, r * 2), fill=255)
    elif kind == "oval":
        d.ellipse((0, 0, w * 2, h * 2), fill=255)
    else:
        d.rectangle((0, 0, w * 2, h * 2), fill=255)
    return m.resize((w, h), Image.LANCZOS)
MASKS = {}
def bg_for(layout):
    """strona + miekkie cienie pod kafelkami (liczone raz na uklad)"""
    if layout in MASKS: return MASKS[layout][0]
    bg = PAGE.copy(); full = any(t["dst"][2] >= 1080 and t["dst"][3] >= 1920 for t in L[layout])
    if not full:
        sh = Image.new("L", LY.CANVAS, 0)
        for t in L[layout]:
            x, y, w, h = t["dst"]; sh.paste(mask_for(t.get("mask"), w, h), (x, y + 22))
        sh = sh.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * .42))
        bg.paste(Image.new("RGB", LY.CANVAS, (115, 89, 69)), (0, 0), sh)
    tm = [mask_for(t.get("mask"), t["dst"][2], t["dst"][3]) if t.get("mask") else None for t in L[layout]]
    MASKS[layout] = (bg, tm); return bg
STK = {}
def sticker_tile(fn, w, h):
    """pelny obrazek naklejki (bez wycinania tla): kadr 'cover', rogi 24 px, kremowa ramka 3 px"""
    key = (fn, w, h)
    if key in STK: return STK[key]
    im = Image.open(f"{W}/stickers/{fn}").convert("RGB"); a = w / h
    iw, ih = im.size
    cw, ch = (iw, iw / a) if iw / ih < a else (ih * a, ih)
    x0, y0 = (iw - cw) / 2, (ih - ch) / 2
    im = im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((w, h), Image.LANCZOS)
    big = Image.new("L", (w * 3, h * 3), 0); ImageDraw.Draw(big).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), radius=72, fill=255)
    m = big.resize((w, h), Image.LANCZOS)
    bord = Image.new("RGB", (w, h), (255, 251, 239)); inner = Image.new("L", (w * 3, h * 3), 0)
    ImageDraw.Draw(inner).rounded_rectangle((9, 9, w * 3 - 10, h * 3 - 10), radius=63, fill=255)
    im.paste(bord, (0, 0), ImageChops.invert(inner.resize((w, h), Image.LANCZOS)))
    STK[key] = (im, m); return STK[key]
def draw(frame, info_layout, tiles, gs=None):
    bg_for(info_layout); canvas = MASKS[info_layout][0].copy(); tm = MASKS[info_layout][1]
    for k, t in enumerate(tiles):
        if gs and info_layout == "grid" and k >= 1 and k - 1 < len(gs):
            d = t["dst"]; im, m = sticker_tile(gs[k - 1], d[2], d[3]); canvas.paste(im, (d[0], d[1]), m); continue
        x, y, w, h = t["src"]; d = t["dst"]
        piece = frame.crop((round(x), round(y), round(x + w), round(y + h))).resize((d[2], d[3]), Image.BICUBIC)
        canvas.paste(piece, (d[0], d[1]), tm[k] if k < len(tm) else None)
    return canvas

dec = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f"{W}/main.mov"] + (["-vf", f"colortemperature=temperature={plan['temperature']}"] if plan.get("temperature") else []) + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-",
                        "-i", f"{W}/main.mov", "-i", f"{W}/sfx.wav",
                        "-filter_complex", "[1:a][2:a]amix=inputs=2:duration=first:normalize=0:weights='1 1',alimiter=limit=0.89[a]",
                        "-map", "0:v", "-map", "[a]", "-frames:v", str(nfr),
                        "-c:v", "libx264", "-profile:v", "high", "-preset", "slow", "-crf", "16", "-maxrate", "16M", "-bufsize", "32M",
                        "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
WARM = Image.new("RGB", LY.CANVAS, (255, 238, 220))
N = 1080 * 1920 * 3
for fr in range(nfr):
    buf = dec.stdout.read(N)
    if len(buf) < N: break
    frame = Image.frombytes("RGB", LY.CANVAS, buf)
    info = LY.frame_info(fr, blocks, plan, fx)
    tt = fr / 30
    gs = next((g["files"] for g in plan.get("grid_stickers", []) if g["t0"] - 0.35 <= tt < g["t1"] + 0.35), None)  # margines: okno naklejek nie moze sie konczyc przed blokiem grid (blysk wycinkow wideo)
    img = draw(frame, info["layout"], info["tiles"], gs)
    if info["xfade"]:
        pl = info["xfade"]["prev"]
        ptiles = [{"dst": t["dst"], "src": LY.crop_for(fx[fr], t["dst"], t["zoom"], t.get("focus", "face"), fy=t.get("fy"))} for t in L[pl]]
        img = Image.blend(img, draw(frame, pl, ptiles), info["xfade"]["alpha"])
    if info["flash"] > 0: img = Image.blend(img, WARM, info["flash"])
    img = img.convert("RGBA")
    for layer in ("back", "front"):
        p = f"{W}/{layer}/o_{fr:05d}.png"
        if os.path.exists(p): img.alpha_composite(Image.open(p).convert("RGBA"))
    enc.stdin.write(img.convert("RGB").tobytes())
    if fr % 150 == 0: print("klatka", fr, "/", nfr, info["layout"])
enc.stdin.close(); enc.wait(); dec.wait()
print("OK ->", OUT)
