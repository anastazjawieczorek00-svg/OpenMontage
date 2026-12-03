#!/usr/bin/env python3
"""
render_richual_intro.py - dynamiczne intro cyklu Richual (Any) BEZ statycznego richual.png.

Buduje szklana karte `labelPlate` z `.claude/skills/skill1/components.js` w palecie Any
(cieple matowe szklo #F3F2EF / #432911, akcent #FFF0A4), tytul Bristol WIELKIE LITERY
`RICHUAL #NN`, pod spodem napis Montserrat Bold, i synchronizuje je ze stalym nagraniem
glosowym `assets/richual_intro.wav` / `.mp3` / `.mov`, dodajac pop/whoosh na wejsciu karty.

usage:
  python render_richual_intro.py --episode 04 --out projects/<id>/renders/richual_intro.mp4
  python render_richual_intro.py --episode 04 --out intro.mp4 --audio assets/richual_intro.mp3
"""
import argparse, json, os, subprocess, sys, tempfile, pathlib

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
COMPONENTS = os.path.join(REPO, ".claude", "skills", "skill1", "components.js")
BRISTOL = os.path.join(REPO, "fonts", "Bristol.otf")
SFX = os.path.join(REPO, "scripts", "patrycja", "sfx_patrycja.py")
FPS = 30


def probe_dur(path):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", path]).strip())


def find_audio(explicit=None):
    if explicit:
        if not os.path.exists(explicit):
            sys.exit(f"BRAK PLIKU AUDIO: {explicit}")
        return explicit
    for ext in ("wav", "mp3", "mov", "m4a", "aac"):
        p = os.path.join(REPO, "assets", f"richual_intro.{ext}")
        if os.path.exists(p):
            return p
    sys.exit("BRAK nagrania intro: dodaj assets/richual_intro.wav (lub .mp3/.mov)")


def audio_only(src, out):
    if src.lower().endswith((".mov", ".mp4", ".m4v")):
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", src,
                        "-vn", "-ac", "2", "-ar", "48000", out], check=True)
        return out
    return src


def build_html(episode, subtitle, footer, palette):
    # Uwaga: sciezki jako file:// URI, zeby Chromium mogl je wczytac z lokalnego HTML.
    comp_uri = pathlib.Path(COMPONENTS).as_uri()
    bristol_uri = pathlib.Path(BRISTOL).as_uri()
    return f"""<!doctype html><html><head><meta charset="utf-8">
<style>
@font-face {{ font-family:'Bristol'; src:url('{bristol_uri}') format('opentype'); font-weight:normal; }}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{background:linear-gradient(160deg,#F7F5F0 0%,#F3F2EF 48%,#ECE7D7 100%);font-family:'Montserrat',sans-serif}}
#root{{position:absolute;inset:0}}
</style></head><body><div id="root"></div>
<script src="{comp_uri}"></script>
<script>
const EP={json.dumps(episode)};
const SUB={json.dumps(subtitle)};
const FOOT={json.dumps(footer)};
const PAL={json.dumps(palette)};
function renderAt(t){{
  const enter=Math.min(1,t/0.85);
  const drift=Math.min(1,t/3.2);
  const root=document.getElementById('root');
  root.innerHTML = COMPONENTS.labelPlate({{
    palette:PAL, progress:enter, y:Math.round(560-24*drift),
    kicker:'FINANSOWY WIECZOREK', title:'RICHUAL #'+EP,
    subtitle:SUB, footer:FOOT, titleSize:104, width:880
  }});
}}
</script></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", required=True, help="numer odcinka, np. 04")
    ap.add_argument("--out", required=True, help="wyjscie .mp4")
    ap.add_argument("--audio", default=None, help="nagranie intro (domyslnie assets/richual_intro.*)")
    ap.add_argument("--palette", default="ana", choices=["ana", "patrycja"])
    ap.add_argument("--subtitle", default="FINANSOWY WIECZOREK")
    ap.add_argument("--footer", default="Zaobserwuj, żeby nie przegapić kolejnej.")
    a = ap.parse_args()
    if not os.path.exists(COMPONENTS):
        sys.exit(f"BRAK components.js: {COMPONENTS}")

    ep = str(a.episode).strip().lstrip("#")
    src = find_audio(a.audio)
    out_abs = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out_abs) or ".", exist_ok=True)

    tmp = tempfile.mkdtemp(prefix="richual_")
    voice = audio_only(src, os.path.join(tmp, "voice.wav"))
    dur = max(1.5, probe_dur(voice))

    # 1) whoosh/pop na wejsciu karty (syntetyczny SFX, bez muzyki)
    sfx_json = os.path.join(tmp, "sfx.json")
    json.dump([[0.06, "whoosh", 0.22], [0.10, "pop", 0.12]], open(sfx_json, "w"))
    whoosh = os.path.join(tmp, "sfx.wav")
    subprocess.run([sys.executable, SFX, sfx_json, whoosh, str(dur + 1)], check=True)

    # 2) HTML + klatki
    html = os.path.join(tmp, "intro.html")
    open(html, "w", encoding="utf-8").write(build_html(ep, a.subtitle, a.footer, a.palette))
    frames = os.path.join(tmp, "frames")
    os.makedirs(frames, exist_ok=True)
    n = int(round(dur * FPS))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:
            b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(pathlib.Path(html).as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        for fr in range(n):
            pg.evaluate(f"renderAt({fr / FPS})")
            pg.screenshot(path=os.path.join(frames, f"f_{fr:05d}.png"))
        b.close()

    # 3) glos + whoosh -> mp4 (H.264, AAC, 30 fps, 1080x1920)
    subprocess.run([
        "ffmpeg", "-nostdin", "-y", "-loglevel", "error",
        "-framerate", str(FPS), "-i", os.path.join(frames, "f_%05d.png"),
        "-i", voice, "-i", whoosh,
        "-filter_complex",
        "[1:a][2:a]amix=inputs=2:duration=first:normalize=0:weights='1 0.8',alimiter=limit=0.89[a]",
        "-map", "0:v", "-map", "[a]", "-frames:v", str(n), "-r", str(FPS),
        "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
        out_abs], check=True)
    print(f"OK -> {out_abs}  ({n} klatek, {dur:.2f} s, RICHUAL #{ep})")


if __name__ == "__main__":
    main()
