# RULES.md — twarde reguły skill1 / PROMPTO (Linux)

## Zawsze
- Pracuj w `projects/<project-id>/`; wynik do `projects/<id>/renders/`. Nigdy do `~/Downloads`.
- Cięcia i dźwięk: prędkość 1.1×, zero pauz > 0,15 s, nigdy nie ucinaj końcówki słowa.
- Bez muzyki w tle; tylko głos + ciche SFX (`key`, `pop`, `cash`, `whoosh`, `swish`, `follow`).
- Wszystko w bezpiecznej strefie 1080×1920: x 113–972, y 218–1538; poniżej y 1190 prawa krawędź x 923.
- Każde pojawienie się elementu = słyszalny efekt dźwiękowy (ciszej niż głos).
- W ostatnich 1.3 s: naklejka IG (`assets/insta_ana.png` / `assets/insta_patrycja.png`) + `follow` (0.25).
- Przed renderem: jedno podsumowanie decyzji (hooki, cytat, naklejki, CTA) i czekaj na „OK”.
- Po „akceptuję” / „posprzątaj”: usuń surowe wideo, `work/`, `masks/`, `back/`, `front/`, `main.mov`.

## Nigdy
- Nie używaj macOS-owych `seg.swift` ani `face.swift` — tylko `rembg`, `mediapipe`, OpenCV, `ffmpeg`.
- Nie wycinaj tła z naklejek (`rembg`) — naklejki to pełne karty `border-radius: 24px` + cień (+ u Patrycji `3px solid #fffbef`).
- Nie generuj obrazów, wideo, głosu ani muzyki AI.
- Nie zmieniaj koloru obrazu u Any (brak korekcji); u Patrycji tylko Exposure −2, Contrast +2, Blacks −2.
- Nie używaj fontów spoza pary marki: Ana = Bristol + Montserrat; Patrycja = Montserrat + SloopScript.
- Nie kładź niczego na twarzy ani poza bezpieczną strefą.
- Nie mieszaj palet: komponenty Any nie mogą zostać żółte w rolce Patrycji (i odwrotnie).
- Nie usuwaj `assets/`, `fonts/`, `skills/`, `scripts/` ani gotowego renderu.
- Nie oddawaj wersji roboczej bez nagłówka, naklejek, SFX i CTA.

## Profile
- **Ana**: akcent `#FFF0A4`, tło `#F3F2EF`, brąz `#432911`, Bristol (nagłówek) + Montserrat.
- **Patrycja**: akcent `#6e0000`, krem `#fffbef`, papier `#f7f3e8`, brąz `#735945`, Montserrat.

## /patrycja1 (łączenie stylów)
- Baza: zasady Patrycji (cięcia, dźwięk, naklejki, CTA, strefa).
- Dodatek: komponenty z `components.js` (`behind-head`, `checklist`, `timeline`, `layers`, `duo-cards`) przemalowane 100% na paletę Patrycji (`COMPONENTS.palettes.patrycja`).
