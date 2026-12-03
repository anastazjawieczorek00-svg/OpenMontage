---
description: Rolka łącząca style Patrycji i Any — baza Patrycji (MAGAZINE) + komponenty skill1 przemalowane w 100% na paletę Patrycji. Użyj, gdy chcesz komponenty Any w estetyce Patrycji.
argument-hint: <wideo źródłowe lub opis rolki>
---

Zadanie: **$ARGUMENTS**

Połącz:
- Bazę: `skills/creative/patrycja-reels.md` + `styles/custom/patrycja-magazine.yaml` (cięcia 1.1×, SFX, naklejki-karty, 5 CTA, IG+follow, strefa).
- Komponenty: `.claude/skills/skill1/components.js` (`labelPlate`, `behindHead`, `checklist`, `timeline`, `layers`, `duoCards`, `cta`).

Zasada koloru: każdy komponent dostaje `palette:"patrycja"` — **zero żółtych/ana akcentów**. Tło papier `#f7f3e8`, akcent wino `#6e0000`, brąz `#735945`, krem `#fffbef`; Montserrat + SloopScript.

Zasady twarde:
- Naklejki z `assets/stickers_patrycja/`, karta 24px + `3px solid #fffbef` + cień, bez rembg.
- Bez muzyki; SFX jak w Patrycji. Ostatnie 1.3 s: `assets/insta_patrycja.png` + `follow`.
- Render: `scripts/patrycja/render_patrycja.py` (lub `render_skill1.py` z `palette:"patrycja"`).
- Przed renderem podsumowanie decyzji + „OK”.

Jeśli brak źródła/opisu, zapytaj zamiast zgadywać.
