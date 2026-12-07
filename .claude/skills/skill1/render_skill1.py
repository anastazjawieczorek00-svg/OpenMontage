#!/usr/bin/env python3
"""
render_skill1.py - renderuje komponenty skill1/PROMPTO na tle (wideo lub kolor) i muxuje dzwiek.

usage:
  python render_skill1.py WORK_DIR OUT.mp4 [--bg work/src.mov] [--audio work/src.mov] [--dur 12]
WORK_DIR/plan.json:
  {"palette":"ana|patrycja","duration":12.0,
   "header":{"text":"...","font":"Bristol"},
   "components":[{"type":"labelPlate","t0":0.2,"t1":3.0,...},\n                {"type":"cta","cta":"obserwuj","t0":1.0,"t1":2.0}, ...],
   "captions":[{"t0":..,"t1":..,"text":".."}], "insta_sticker":"assets/insta_ana.png"}
"""
import sys, os, json, subprocess, argparse, pathlib
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30


def probe_dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "default=nw=1:nk=1", path]).strip())


def launch(p):
    try:
        return p.chromium.launch()
    except Exception:
        return p.chromium.launch(channel="chrome")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("work")
    ap.add_argument("out")
    ap.add_argument("--bg", default=None)
    ap.add_argument("--audio", default=None)
    ap.add_argument("--dur", type=float, default=None)
    ap.add_argument("--bg-color", default="#F3F2EF")
    a = ap.parse_args()

    W = os.path.abspath(a.work); OUT = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    plan = json.load(open(os.path.join(W, "plan.json")))
    dur = a.dur or plan.get("duration") or (probe_dur(a.bg) if a.bg else 10.0)
    N = max(1, int(round(dur * FPS)))

    # sciezki do plikow w planie (naklejka IG) -> file://
    if plan.get("insta_sticker"):
        p = plan["insta_sticker"]
        cand = [p] if os.path.isabs(p) else [os.path.join(W, p), os.path.join(os.path.dirname(HERE), "..", "..", p)]
        for c in cand:
            if os.path.exists(c):
                plan["insta_sticker"] = pathlib.Path(c).resolve().as_uri(); break

    # 1) warstwa komponentow (PNG z przezroczystoscia)
    from playwright.sync_api import sync_playwright
    outdir = os.path.join(W, "skill1_front"); os.makedirs(outdir, exist_ok=True)
    tpl = pathlib.Path(os.path.join(HERE, "overlay_skill1.html")).as_uri()
    init = f"window.PLAN={json.dumps(plan, ensure_ascii=False)};window.DUR={dur};"
    with sync_playwright() as pw:
        b = launch(pw)
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.add_init_script(init)
        pg.goto(tpl)
        # wymus zaladowanie Bristola przed pierwszym pomiarem/klatka (font laduje sie leniwie)
        pg.evaluate("Promise.all([document.fonts.load('96px Bristol'), document.fonts.load('800 40px Montserrat')])")
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
        if not pg.evaluate("document.fonts.check('96px Bristol')"):
            print("UWAGA: font Bristol sie nie zaladowal (sprawdz fonts/Bristol.otf) - naglowek bedzie w zastepczym foncie!")
        for fr in range(N):
            pg.evaluate(f"render({fr / FPS})")
            pg.screenshot(path=os.path.join(outdir, f"o_{fr:05d}.png"), omit_background=True)
        b.close()

    # 2) tlo + kompozycja + dzwiek
    audio = a.audio or (a.bg if a.bg else None)
    bg = a.bg
    enc_cmd = ["ffmpeg", "-nostdin", "-y", "-loglevel", "error",
               "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-"]
    if audio and os.path.exists(audio):
        enc_cmd += ["-i", audio]
    enc_cmd += ["-map", "0:v"]
    if audio and os.path.exists(audio):
        enc_cmd += ["-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    enc_cmd += ["-frames:v", str(N), "-c:v", "libx264", "-preset", "medium", "-crf", "16",
                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
                "-colorspace", "bt709", "-movflags", "+faststart", OUT]
    enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)
    dec = None
    if bg:
        dec = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", bg,
                                "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    col = a.bg_color.lstrip("#")
    base_rgb = tuple(int(col[i:i + 2], 16) for i in (0, 2, 4))
    NBYTES = 1080 * 1920 * 3
    for fr in range(N):
        if dec:
            buf = dec.stdout.read(NBYTES)
            if len(buf) < NBYTES:
                base = Image.new("RGB", (1080, 1920), base_rgb)
            else:
                base = Image.frombytes("RGB", (1080, 1920), buf)
        else:
            base = Image.new("RGB", (1080, 1920), base_rgb)
        base = base.convert("RGBA")
        fp = os.path.join(outdir, f"o_{fr:05d}.png")
        if os.path.exists(fp):
            base.alpha_composite(Image.open(fp).convert("RGBA"))
        enc.stdin.write(base.convert("RGB").tobytes())
        if fr % 120 == 0:
            print("klatka", fr, "/", N)
    enc.stdin.close(); enc.wait()
    if dec: dec.wait()
    print("OK ->", OUT)


if __name__ == "__main__":
    main()
