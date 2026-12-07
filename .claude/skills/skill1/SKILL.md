# SKILL1 / PROMPTO — komponenty i montaż na Linuksie (OpenMontage)

Skill `skill1` (PROMPTO) to zestaw **wielokrotnego użytku komponentów wizualnych** oraz reguł montażu
dla rolek Any i Patrycji. Działa w OpenMontage na Linuksie / GitHub Codespaces — **bez macOS-owych
`seg.swift` i `face.swift`**. Zamiast nich używa Pythona: `rembg` (maski), `mediapipe`/OpenCV (twarz)
oraz systemowego `ffmpeg`.

## Pliki

| plik | rola |
|---|---|
| `SKILL.md` | ten dokument — profile, komponenty, zasady łączenia stylów |
| `RULES.md` | twarde reguły (czego nie wolno) |
| `components.js` | komponenty HTML: `labelPlate`, `behindHead`, `checklist`, `timeline`, `layers`, `duoCards`, `cta` + palety marek |
| `prep_linux.py` | transkrypcja (`faster-whisper`), maski (`rembg`), twarze (`mediapipe`/OpenCV/ffmpeg) |
| `analyze.py` | automatyczna analiza `words2.json`: 3 hooki/mastheady, cytat, kwoty (z gwiazdką), CTA → `analysis.json` |
| `overlay_skill1.html` | szablon renderujący komponenty na kanwie 1080×1920 (paleta z `plan.json`) |
| `render_skill1.py` | renderer: komponuje warstwę komponentów na tle (wideo lub kolor) i muxuje dźwięk |
| `requirements.txt` | zależności Pythona (`pip install -r`) |

## Profile marek

### Ana — FINANSOWY WIECZOREK
- akcent: pastelowy żółty **#FFF0A4**
- tło/szkło: **#F3F2EF**, brąz **#432911**, tusz **#1A0F00**
- fonty: **Bristol** (nagłówek, WIELKIE LITERY) + **Montserrat** (reszta)
- paleta w `components.js`: `COMPONENTS.palettes.ana`

### Patrycja — MAGAZINE
- akcent: wino **#6e0000**
- krem **#fffbef**, papier **#f7f3e8**, brąz nagłówków **#735945**
- font: **Montserrat** (wszystkie role)
- paleta w `components.js`: `COMPONENTS.palettes.patrycja`

## Komponenty (`components.js`)

Wszystkie funkcje przyjmują obiekt opcji i zwracają string HTML. `progress` (0..1) steruje animacją wejścia.

| komponent | opis | typowe użycie |
|---|---|---|
| `labelPlate` | szklana karta (matte glass, akcent, tytuł, podtytuł) | intro Richual, tytuły, CTA |
| `behindHead` | karta za głową mówcy | tło pod twarzą |
| `checklist` | lista numerowana z ✓ | wyliczenia |
| `orzech` | kremowa karta ze zdaniem „po co to oglądać” zaraz po hooku (opcje: `text`, `x`, `y`, `w`, `size`) | rolki mówione Any, ~2,5–6 s |
| `timeline` | pozioma os z punktami | kroki / daty |
| `layers` | stos warstw | „co wpływa na…” |
| `duoCards` | dwie karty obok siebie | porównania |
| `cta` | 5 animowanych CTA: `obserwuj`, `komentarz`, `wyslij`, `link_w_bio`, `zapisz` | końcówka rolki |

Przykład (JS w przeglądarce / Playwright):
```js
document.getElementById('root').innerHTML =
  COMPONENTS.labelPlate({ palette:'ana', title:'RICHUAL #04', subtitle:'FINANSOWY WIECZOREK', progress:1 });
```

## Adaptacja Linuksowa (zamiast macOS)

- **Zamiast `seg.swift`** → `rembg` (`u2net_human_seg`) w `prep_linux.py masks`.
- **Zamiast `face.swift`** → `mediapipe` (solutions lub Tasks) → OpenCV Haar → maska postaci (fallback).
- **Zamiast macOS AVFoundation** → systemowy `ffmpeg` (cięcie, skala, kolor, mux, loudnorm).
- Wszystko w venv OpenMontage; zero zależności Apple.

## Renderowanie

1. Przygotuj `work/`:
   ```
   work/src.mov            surowe nagranie
   work/plan.json          plan komponentów (patrz niżej)
   work/words.json         transkrypcja word-level (prep_linux.py words)
   ```
2. Transkrypcja i twarze:
   ```
   python .claude/skills/skill1/prep_linux.py words work/src.mov work/words.json
   python .claude/skills/skill1/prep_linux.py faces work/src.mov work/faces.json
   ```
   Automatyczna analiza (hooki, cytat, kwoty, CTA):
   ```
   python .claude/skills/skill1/analyze.py work/words2.json work/analysis.json
   ```
   `analysis.suggested_plan` to baza `plan.json`; pokaż wynik i poczekaj na „OK”.
3. Render komponentów na tle:
   ```
   python .claude/skills/skill1/render_skill1.py work projects/<id>/renders/out.mp4 --bg work/src.mov --audio work/src.mov
   ```
   `plan.json`:
   ```json
   {
     "palette": "ana",
     "duration": 12.0,
     "header": {"text": "FINANSOWY WIECZOREK", "font": "Bristol"},
     "components": [
       {"type": "labelPlate", "t0": 0.2, "t1": 3.0, "title": "RICHUAL #04", "subtitle": "FINANSOWY WIECZOREK"},
       {"type": "orzech", "t0": 2.6, "t1": 6.0, "text": "Jeśli ..., pokażę Ci 3 ..., po których ..."},
       {"type": "checklist", "t0": 6.2, "t1": 8.0, "items": ["Pierwszy krok", "Drugi krok", "Trzeci krok"]},
       {"type": "cta", "t0": 9.0, "t1": 11.8, "cta": "obserwuj"}
     ]
   }
   ```

## Zasada łączenia stylów (`/patrycja1`)

Gdy Ana prosi o połączenie `/patrycja` ze `/skill1` (komenda `/patrycja1`):
- **Zachowaj zasady Patrycji**: cięcia (1.1×, zero pauz, koniec 0.3 s), dźwięk (bez muzyki, SFX), naklejki (pełne karty 24px), CTA, bezpieczna strefa, fonty Montserrat/SloopScript.
- **Wybrane sceny wzbogać** komponentami z `components.js` (`behind-head`, `checklist`, `timeline`, `layers`, `duo-cards`).
- **Przemaluj komponenty 100% na paletę Patrycji**: `#fffbef`, `#f7f3e8`, `#735945`, `#6e0000`, font **Montserrat**. Używaj `COMPONENTS.palettes.patrycja` — żadnych żółtych akcentów Any ani Bristolu w rolce Patrycji.
- Kolejność montażu i skrypty Patrycji (`scripts/patrycja/`) pozostają nadrzędne; komponenty są dodatkiem, nie zamiennikiem.

## Automatyzacja i akceptacja

- Gdy podano TYLKO nazwę pliku (np. `/ana film.mov`, `/patrycja film.mov`), przeanalizuj całą transkrypcję, wykryj CTA, kwoty (gwiazdka + przypis) i przedstaw **jedno podsumowanie** (3 hooki, cytat, naklejki, CTA) przed renderem. Czekaj na „OK”.
- W ostatnich 1.3 s pokaż stałą naklejkę IG (`assets/insta_ana.png` / `assets/insta_patrycja.png`) z dźwiękiem `follow` (0.25).
- Po „akceptuję” / „posprzątaj” usuń surowe wideo i `work/`, `masks/`, `back/`, `front/`, `main.mov`; nigdy nie ruszaj `assets/`, `fonts/`, `skills/`, `scripts/` ani gotowego renderu.

## Wymagania

```
pip install -r .claude/skills/skill1/requirements.txt
playwright install chromium
```
Fonty: `fonts/Bristol.otf` (Ana), `fonts/SloopScript.ttf` (Patrycja); Montserrat systemowo.
