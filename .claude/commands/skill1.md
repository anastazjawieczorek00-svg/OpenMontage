---
description: Uruchom PROMPTO / skill1 — uniwersalne komponenty i pipeline montażu (labelPlate, behindHead, checklist, timeline, layers, duoCards, cta) na Linuksie (rembg/mediapipe/ffmpeg zamiast seg.swift/face.swift).
argument-hint: <zadanie: przygotuj | render | komponent | ...>
---

Zadanie: **$ARGUMENTS**

Czytaj i stosuj:

1. `.claude/skills/skill1/SKILL.md` — profile, katalog komponentów, adaptacja Linux, reguła `/patrycja1`, render, zależności.
2. `.claude/skills/skill1/RULES.md` — twarde reguły (cięcia, dźwięk, strefa, zakazy).
3. `.claude/skills/skill1/components.js` — komponenty i palety `ana`/`patrycja`.
4. `.claude/skills/skill1/prep_linux.py`, `analyze.py`, `overlay_skill1.html`, `render_skill1.py` — pipeline.
5. `.claude/skills/skill1/requirements.txt` — zależności (`pip install -r`).

Zasady:
- Linux-only: `rembg` (maski), `mediapipe`/OpenCV (twarz), `faster-whisper` (słowa), `ffmpeg`. Nie używaj `seg.swift`/`face.swift`.
- Cięcia 1.1×, bez pauz > 0.15 s, bez muzyki, SFX ciszej niż głos.
- Paleta zależna od marki; nie mieszaj kolorów. Naklejki bez rembg.
- Przed renderem pokaż plan (`plan.json`) i czekaj na „OK”.

Jeśli brakuje zależności, uruchom `pip install -r` / `playwright install chromium` i zgłoś to. Jeśli zadanie jest niejasne, zapytaj.
