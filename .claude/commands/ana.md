---
description: Rolka Any — FINANSOWY WIECZOREK (żółty akcent #FFF0A4, Bristol + Montserrat, dynamiczne intro Richual, 5 CTA, naklejka IG + follow). Wynik do projects/<id>/renders/.
argument-hint: <wideo źródłowe lub opis rolki>
---

Zadanie: **$ARGUMENTS**

Postępuj wyłącznie według:

1. `skills/creative/ana-reels/SKILL.md` — pełny workflow (cięcia/dźwięk, wygląd, automatyzacja, CTA, naklejki, sprzątanie).
2. `.claude/skills/skill1/components.js` — `labelPlate` (dynamiczne intro Richual), `behindHead`, `checklist`, `timeline`, `layers`, `duoCards`, `cta`; paleta `ana`.
3. `scripts/ana/render_richual_intro.py` — dynamiczne intro z `assets/richual_intro.*`.

Zasady twarde:
- Paleta Any: akcent `#FFF0A4`, tło `#F3F2EF`, brąz `#432911`; fonty Bristol (`fonts/Bristol.otf`) + Montserrat. **Bez korekcji koloru obrazu.**
- Intro Richual: dynamiczne (`labelPlate`), nie statyczny `richual.png`; dźwięk `whoosh`/`pop`.
- Naklejki: pełne obrazki z `assets/stickers_ana/` (`index.json`), karta `border-radius:24px`, cień; **bez rembg**.
- **Orzech po hooku (od 7.12.2026):** w każdej rolce mówionej jedno zdanie „po co to oglądać” zaraz po hooku, schemat „Jeśli… pokażę Ci N…”; komponent `orzech` (`components.js`), 3 propozycje w podsumowaniu do akceptu; szczegóły w SKILL.md (Część 6).
- Bez muzyki; SFX `key/pop/cash/whoosh/swish/follow`. Ostatnie 1.3 s: `assets/insta_ana.png` + `follow`.
- Wynik zapisuj w `projects/<id>/renders/`, nigdy w `~/Downloads`. Przed renderem pokaż podsumowanie i czekaj na „OK”.

Jeśli nie podano wideo ani opisu, zapytaj o źródło zamiast zgadywać.
