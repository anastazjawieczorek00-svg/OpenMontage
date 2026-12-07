# SKILL: MONTAŻ ROLEK PATRYCJI KUŹMIUK – STYL MAGAZINE

## CZĘŚĆ 2: GUIDELINE – styl MAGAZINE dla rolek Patrycji Kuźmiuk (nadrzędny)
Wersja 02.12.2026 (aktualizacja: SloopScript z `fonts/`, naklejki bez wycinania tła, 5 animowanych CTA, automatyzacja z nagrania). Jeśli coś w OpenMontage (skille etapów, domyślne ustawienia narzędzi) jest sprzeczne z tym dokumentem – wygrywa ten dokument.

### 0. Idea stylu
Rolka wygląda jak **żywa okładka i rozkładówka magazynu o finansach**: kremowy papier, tytuł jak na okładce, nagranie Patrycji jako zdjęcie redakcyjne, siatki kadrów, wielkie cytaty (pull quotes). Elegancko, quiet luxury – ale **dynamicznie**: układ strony zmienia się co ok. 2 s, w środku kafelków zmienia się zbliżenie, bez pauz w mowie.
Grupa docelowa: kobiety z rodzinami i kredytem oraz singielki. Ton: spokojny, konkretny, z klasą.

### 1. Fonty – TYLKO dwa
| font | gdzie | jak |
|---|---|---|
| **Montserrat** | wszystko: masthead (nagłówek), linia wydania, napisy, cytaty, kwoty, CTA, stopka | ExtraBold 800 (masthead, cytaty, kwoty, CTA), Bold 700 (napisy), SemiBold 600 (drobne linie z rozstrzeleniem liter) |
| **Sloop Script** | jedno słowo-akcent w mastheadzie (np. „masz”, „odzyskać”) | **Lokalny font SloopScript z folderu `fonts/`** podpięty przez `@font-face` w `overlay_magazine.html`. Renderowane bezpośrednio jako ostylowany tekst HTML (małe litery, kolor `#6e0000`, wysokość ~1.8x fontu mastheadu, płynne pojawienie się po napisaniu tekstu). **BRAK wymogu plików `sloop_*.png` z Canvy** – w `plan.json` pole `sloop` to słowo, np. `"sloop": "masz"` (stara nazwa `sloop_masz.png` też zadziała, bo skrypt wyciąga z niej słowo). |

**Zakazane:** Impact (żadnych dużych słów w Impakcie), szeryfy, mono, każdy inny font. Myślnik zawsze krótki „-”. „Ty”, „Twoje”, „Ci” – wielką literą.

### 2. Kolory (paleta marki – nic poza nią)
krem **#fffbef** · papier **#f7f3e8** · brąz napisów **#896a55** · brąz nagłówków **#735945** · wino **#6e0000**.
Bez bieli, bez czerni graficznej, bez pomarańczu, neonów i gradientów w kolorach spoza palety.

### 3. Obraz nagrania
- **Ekspozycja −2, Kontrast +2, Czernie −2.** Nic więcej (bez HSL, LUT, filtrów, wygładzania skóry). Wpisane w `cut.py`.
- Oryginalne tło nagrania; bez wycinania Patrycji.
- Prędkość **1.1×**, 30 fps, 1080×1920, H.264, AAC 48 kHz, koniec **0,3 s** po ostatnim słowie.

### 4. Cztery układy strony (zmiana co ~2 s, zawsze na cięciu)
| układ | wygląd | kiedy |
|---|---|---|
| **cover** | nagranie na cały ekran, cienka kremowa ramka 36 px od krawędzi, u góry **kremowy pasek mastheadu** z cienkimi liniami w kolorze wina | pierwsze ~2 s (hook) i CTA na końcu, potem co kilka bloków |
| **frame** | papier, nagranie jako zdjęcie 900×1250 (x 90, y 400) z kremową ramką i miękkim cieniem, pod nim stopka „KUŹMIUK FINANSE” między liniami | zwykłe zdania, **kwoty** |
| **grid** | siatka: duży kafel 960×840 + dwa małe 470×470 (zbliżenie na twarz i szeroki kadr), numerki „01/02” | wyliczenia, zmiana rytmu |
| **split** | nagranie na górnej połowie (do y 1060), pod nim papier z **wielkim cytatem** | **cytaty** |
Kolejność bazowa: cover → frame → grid → cover → split → frame → cover → grid → split… (sąsiednie bloki nigdy nie mają tego samego układu). Twarz Patrycji zawsze w kadrze, pod paskiem mastheadu. W każdym ujęciu (~0,9 s) zmienia się zbliżenie dużego kafla: 1.0 / 1.18 / 1.34 / 1.08 / 1.26 / 1.42.
Własny układ w danym momencie można wymusić w `plan.json` → `layouts`.

### 5. Masthead (nagłówek jak tytuł okładki)
- U góry, wyśrodkowany: **linia wydania** (Montserrat 600, 20 px, rozstrzelenie .34em, np. „EDUKACJA FINANSOWA”), pod nią **masthead**: Montserrat 800, CAPS, 60 px, #735945 + słowo **Sloop** (font SloopScript, małe litery, #6e0000, ~1.8x wysokość fontu mastheadu) zaraz obok, w tej samej linii.
- Na układach cover/split masthead stoi na **kremowym pasku** (krem 92%, linie #6e0000 2 px), na frame/grid – na papierze.
- Treść bardzo krótka – tylko wprowadzenie do słowa Sloop: „TO, CO [masz]”, „ILE [masz] ?”, „CZY TO [wystarczy] ?”. Pytajnik stoi za Sloop. Słowa Sloop nigdy nie zmniejszaj – skracaj masthead.
- Animacja: maszyna do pisania (26 znaków/s) + cichy dźwięk klawiatury; słowo Sloop pojawia się łagodnie po napisaniu tekstu.
- Pierwszy masthead = hook budzący ciekawość (nie powtarza liczby z mowy).

### 6. Napisy do mowy
- **Każde wypowiedziane słowo** na ekranie, po 1–2 słowa, bez przerw, dokładnie z mową.
- Montserrat 700, 44 px, #896a55 na kremowej ramce #fffbef (zaokrąglenie 14 px, delikatny cień), pod twarzą (cover/frame ok. y 1390, grid pod twarzą w dużym kaflu, split pod nagraniem).
- **Wyróżnienie** (max 2 na rolkę): to samo, ale krem na winie #6e0000.

### 7. Cytaty (pull quotes) – zamiast dużych słów
- Na układzie **split**: na papierze pod nagraniem – wielki cudzysłów „ w kolorze wina (150 px), tekst Montserrat 800, 62 px, CAPS, #735945, opcjonalny podpis „— PATRYCJA KUŹMIUK”.
- Na innych układach: kremowa karta z liniami wina u góry i dołu, „ 96 px, tekst 48 px CAPS, z boku twarzy, nigdy na niej.
- Treść cytatu = **dokładnie** zdanie wypowiedziane przez Patrycję (może być skrócone, nie zmienione). 1–2 cytaty na rolkę.
- Wejście: uniesienie 26 px + pojawienie się 0,25 s, cichy pop.

### 8. Kwoty
- Kremowa karta z liniami wina, mały podpis nad liczbą (Montserrat 600, 22 px, rozstrzelony, np. „ZWROT Z PODATKU”), liczba Montserrat 800, 112 px, #6e0000, zapis „5 425 ZŁ *”, ok. 1,6 s, cichy dźwięk kasy.
- Przykładowe liczby → gwiazdka i przypis „* przykład poglądowy” (Montserrat 600, 22 px, nisko, tylko gdy liczba jest na ekranie).

### 9. CTA
Na końcu układ cover: w miejscu mastheadu samo hasło (np. „ANALIZA”), Montserrat 800, ok. 88 px, #6e0000, na kremowym pasku, maszyna do pisania 14 znaków/s + klawiatura. Hasło tylko takie, jakie pada w nagraniu.
Pod hasłem pokaż **1 z 5 minimalistycznych animacji CTA** (pole `cta.type`): `obserwuj`, `komentarz`, `wyslij`, `link_w_bio`, `zapisz` – w palecie Patrycji (krem/wino), z dźwiękiem (follow / pop / whoosh). Szczegóły w CZĘŚCI 3, sekcja „5 animowanych CTA”.
W ostatnich **1.3 s** każdej rolki zawsze pokaż stałą naklejkę konta IG `assets/insta_patrycja.png` (zrzut profilu) z efektem pop i dźwiękiem `follow` (głośność 0.25), w bezpiecznej strefie, nigdy na twarzy. **Duża, ale NAD napisami: domyślnie 300 px szerokości, wyśrodkowana, y 1090** (`insta_sticker_w` / `_x` / `_y` w `plan.json`). Przycisk CTA nad nią: `cta.widget_scale` 2.2 i `cta.widget_y` 930. Przycisk „OBSERWUJ” ma ikonkę Instagrama.

### 10. Naklejki
4–6 na rolkę, realne zdjęcia / karty w klimacie quiet luxury.
**NIE wycinaj tła** (nie używaj `rembg` do naklejek). Każda naklejka ma być pełnym obrazkiem w formie karty/wycinka z zaokrąglonymi rogami (`border-radius: 24px`), cieniem (`box-shadow: 0 10px 20px rgba(80,55,40,0.25)`) oraz cienką kremową ramką (`3px solid #fffbef`).
Hierarchia wyboru: `stickers/` w projekcie → `assets/stickers_patrycja/` (przez `index.json`) → darmowe bazy (Pexels / Wikimedia Commons – WYŁĄCZNIE realne fotografie quiet luxury / minimalist / warm beige & brown; zakaz clipartów, kreskówek, ikon i neonów), zawsze w formie pełnego kadru z zaokrąglonymi rogami 24px.

### 11. Dźwięk
Głos z nagrania (−14 LUFS), **bez muzyki**. Efekty cicho: klawiatura 0.18 (masthead, CTA), pop 0.25 (cytat), 0.15 (naklejka), kasa 0.09 (kwota), `whoosh`/`swish` (CTA wyslij/link), `follow` (chime 0.25 przy naklejce IG i CTA obserwuj).

### 12. Cięcia i dynamika
- Start na pierwszym słowie, koniec zaraz po ostatnim, **nigdy nie ucinaj końcówki słowa**; każda pauza > 0,15 s wycięta.
- Wycinasz: zerknięcia w notatki, zdublowane podejścia (zostaje ostatnie czyste), przejęzyczenia, „yyy”, dygresje, zdania spowalniające.
- Po cięciu nagranie nigdy się nie cofa ani nie powtarza.
- Dynamika = zmiana układu co ~2 s + zmiana zbliżenia co ~0,9 s + elementy pojawiające się w rytm mowy.

### 13. Bezpieczna strefa Instagrama (1080×1920)
Teksty i naklejki: x 113–972, y 218–1538; poniżej y 1190 prawa krawędź x 923. Szablon sam przesuwa elementy do strefy i ostrzega, gdy coś jest za szerokie albo zasłania twarz.

### 14. Kontrola przed oddaniem
Liczbowo (`qc.py`, zero FAIL): format, 1.1×, brak cofnięć, brak pauz > 0,15 s, koniec 0,3 s, każde słowo napisane, napisy bez przerw, cytaty + wyróżnienia ≤ 4, naklejki 4–6, brak Impactu, układ zmienia się (średnio ≤ 3,5 s), głośność −14 LUFS, Ty/Twoje wielką literą, brak długich myślników.
Wizualnie (Ana na `qc_sheet.jpg`): Sloop w linii z mastheadem, masthead nie wchodzi na twarz, cytaty czytelne, kolor skóry naturalny.

### 15. Poprawki Any
- 02.12.2026: nowy styl MAGAZINE zastępuje pasek papieru, wycinanie Patrycji i duże słowa w Impakcie. Fonty tylko Montserrat + Sloop Script. Kolor: Ekspozycja −2, Kontrast +2, Czernie −2.
- 02.12.2026: SloopScript renderowany z `fonts/` przez `@font-face` (bez PNG z Canvy). Naklejki w zaokrąglonych kartach 24px z kremową ramką i cieniem, bez wycinania tła. Dodano 5 animowanych CTA, naklejkę IG + `follow` w ostatnich 1.3 s oraz automatyczną analizę nagrania (hook/CTA/kwoty).
- 04.12.2026 (rolka reklama3, poprawki Any - mają pierwszeństwo):
  - **Sloop bez ogonków:** font SloopScript nie ma ą ę ś ć ź ż ń, a „ł” wygląda jak „t”. Słowo Sloop w mastheadzie wybieraj tylko z liter bez tych znaków (np. „zapisy”, „choroby”, „karencja”, „wykluczenia”, „odmowa”). `render_patrycja.py` przerywa pracę, gdy słowo je zawiera. Reszta mastheadu (Montserrat) może mieć ogonki.
  - **Brak „przeskoków” obrazu:** układ musi zmieniać się DOKŁADNIE na klatce cięcia. `layouts.py` liczy układ po środku klatki `(fr+0.5)/FPS` (nie `fr/FPS`) - inaczej 1-2 klatki przed/po cięciu pokazują stary układ i widać „przebitkę”. Po montażu sprawdź, że każda zmiana układu w `W/layouts.json` pada na klatkę `round(t0*30)`.
  - **Wygładź twarz:** surowe `faces.json` z detektora Haar drży. Po kroku `faces` zastosuj medianę (okno 21) + Gaussa (σ=7) na każdej kolumnie (x, y, w, h), dopiero potem układy i kadrowanie.
  - **Układ grid = 1 duży kafel Patrycji + 2 małe kwadraty z NAKLEJKAMI** (zdjęcia z `stickers/` lub `assets/stickers_patrycja/`), NIE kolejne kadry Patrycji. W `plan.json` dla każdego bloku grid dodaj `"grid_stickers":[{"t0":2.5,"t1":5.0,"files":["portfel_pusty.jpg","lupa.jpg"]}]` (dokładnie 2 pliki, dobrane do słów w tym czasie; czasy bloku grid z `W/layouts.json`). Bez wpisu kafelki wracają do wycinków wideo - to błąd.
  - **Okna `grid_stickers` muszą pokrywać cały blok grid** (compose ma margines 0,35 s, ale i tak wpisuj t0/t1 = granice bloku z `W/layouts.json`). Okno kończące się wcześniej dawało 2-klatkowy błysk wycinków wideo (np. ok. 39,8 s).
  - **Koniec rolki, bez zasłaniania napisów:** napisy stoją ok. y 1390-1450, więc przycisk CTA i naklejka IG muszą być NAD nimi: `cta.widget_scale` 2.2, `cta.widget_y` 930, `insta_sticker_w` 300, `insta_sticker_y` 1090 (wyśrodkowana). Wersja 400 px / y 1235 zasłaniała napisy.
  - Kontrola błysków: policz różnice kolejnych klatek (ffmpeg, skala 270x480); skoki > 7 muszą wypadać na granicach układów lub ujęć z `layouts.json`, inne to błąd.
  - **Naklejkę IG można wyłączyć** polem `"no_insta_sticker": true` w `plan.json` (Ana usunęła ją w reklama3 - była za mała, a większa zasłaniała napisy). Domyślnie dalej się pokazuje.
  - **Kontrast (06.12.2026, styl MAGAZINE):** więcej bordowych (#6e0000) akcentów. Ramka okładki i kafelków bordowa 5 px (+ cienka kremowa obwódka), linie paska nagłówka 6 px, linia „KUŹMIUK FINANSE” bordowa i pełna. Napisy ze słowami kluczowymi (`plan.strong_words`: lista słów, np. wypłaty, choroby, karencja, wyłączenia) w bordowym boksie z kremowym, pogrubionym tekstem; każdy napis i tak zostaje (nie pomijaj słów). Cytaty: bordowa karta z kremowym tekstem (układ kart) lub bordowy tekst z grubą kreską z lewej (split). Kwoty (`amounts`) ZAWSZE na bordowym tle z kremowym tekstem.
  - **Temperatura barwowa (04.12.2026):** obraz lekko schłodzony, bo lampka dawała żółte światło. `plan.temperature: 7300` (K, filtr `colortemperature`; 6500 = neutralnie), podobnie jak „−3” w programach do montażu. Gdy dalej za ciepło, 7800.
  - **Komponenty skill1 (lista, oś czasu, animowane CTA) w rolkach Patrycji domyślnie NIE** - Ana odrzuciła je w reklama3. Dodawaj tylko na wyraźną prośbę.
  - **Przypadki słów:** formy rodzaju z transkrypcji (np. „przeczytałeś”) zostają tak, jak mówi Patrycja, jeśli Ana tak zdecyduje; o każdej wątpliwej formie zapytaj.
  - **Obrazek ilustrujący moment (np. kule do „Złamiesz nogę”):** gdy przy opisie jest puste miejsce, wstaw pasującą naklejkę, przyciętą poziomo, duże (ok. 340 px), wyśrodkowaną pod napisem.
  - **Przepis reklama3 v12 (07.12.2026, zaakceptowany przez Anę - tak montować domyślnie):** bordowe ramki/linie, słowa kluczowe w bordowych boksach (`plan.strong_words`), kwoty na bordowym tle, `plan.temperature` 7300, brak naklejki IG na końcu (`no_insta_sticker`), kafelki grid = Patrycja + 2 naklejki, pasująca naklejka w pustych miejscach.
  - **Weryfikacja napisów przed renderem:** uruchom `python3 scripts/patrycja/transcribe_sherpa.py main.mov` (druga, niezależna transkrypcja, działa też w chmurze) i porównaj z `words2.json`. Patrycja zwraca się do widza formami MĘSKIMI („przeczytałeś”, „byłeś”, „chorowałeś”, „będziesz dzwonił”); usuń słowa dopisane przez ASR (np. „po zakupie”). Wątpliwe miejsca wypisz Anie.
  - **Cytaty bez podpisu:** pod cytatem NIE ma podpisu „Patrycja Kuźmiuk”. Nie dawaj pola `by`.
  - **Naklejka IG na końcu większa:** patrz sekcja 9 (400 px, wyśrodkowana) oraz `cta.widget_scale` / `cta.widget_y`.
  - **Środowisko (VM na Macu Any):** brak Chromium (Playwright i HuggingFace zablokowane) - `render_patrycja.py` i `compose_patrycja.py` uruchamiaj w kontenerze w chmurze, a transkrypcję i cięcie na maszynie z plikiem. Procesy w tle giną po zakończeniu wywołania: każdy krok ma się zmieścić w jednym wywołaniu ≤ 180 s. Dysk `$HOME` bywa pełny - pracuj w `/tmp`. Plik > 400 MB (np. 4K) nie da się przekazać: z maszyny wytnij klipy (4 równolegle), sklej w `cond.mov` 1080x1920 i przemapuj słowa. Gdy faster-whisper nie pobierze modelu: sherpa-onnx whisper-turbo + Silero VAD z GitHub releases (`max_tokens_per_second` 24, inaczej ucina transkrypcję).
  - **Transkrypcja:** Whisper myli formy rodzaju (męskie zamiast żeńskich: „byłaś”, „przeczytałaś”). Popraw na formę żeńską do Patrycji/odbiorczyni i wypisz wszystkie wątpliwe miejsca Anie.
  - Sprzątanie: kopie robocze (`_reklama3_work`) kasuj dopiero po „akceptuję”; oryginalnego nagrania nie ruszaj.

---

## CZĘŚĆ 3: INSTRUKCJA MONTAŻU W OPENMONTAGE

### Jak to działa w OpenMontage
- Pipeline **`talking-head`**, playbook **`patrycja-magazine`** (`styles/custom/patrycja-magazine.yaml`), skill **`skills/creative/patrycja-reels.md`** (= CZĘŚĆ 2 + CZĘŚĆ 3). Ten skill **ma pierwszeństwo przed ogólnymi skillami etapów** talking-head we wszystkim, co dotyczy stylu, cięć, napisów, dźwięku i składania.
- Etapy edit i compose robisz **skryptami z `scripts/patrycja/`** (pipeline pozwala na `custom_scripts`). **Nie używaj:** `silence_cutter`, domyślnej kompozycji Remotion/HyperFrames, `subtitle_gen` + burn-in, `color_grade`, `bg_remove` (do naklejek), muzyki, generatorów obrazów/wideo/głosu.
- Workspace: `projects/<project-id>/` (kebab-case z tematu), folder roboczy `W = projects/<project-id>/work`, wynik `projects/<project-id>/renders/final.mp4`. Checkpointy i artefakty jak w `AGENT_GUIDE.md`.
- Koszt: 0 zł, bez kluczy API.

### Wymagania (raz, w venv OpenMontage)
```
make setup
pip install faster-whisper mediapipe opencv-python rembg onnxruntime pillow numpy scipy playwright
playwright install chromium
```
Fonty w repo: **`fonts/SloopScript.ttf`** (Sloop) oraz **`fonts/Bristol.otf`** (Ana / wspólne komponenty). Montserrat musi być dostępny systemowo (wszystkie grubości 600/700/800).

### Wejście od Any (kopiujesz do `W`)
```
W/src.mov              surowe nagranie Patrycji
W/stickers/*.png       4-6 naklejek (PEŁNE obrazki - bez wycinania tła)
W/sfx/key.wav pop.wav cash.wav   (opcjonalnie - inaczej syntetyczne; dostępne też whoosh/swish/follow)
```
Słowo Sloop podajesz w `plan.json` jako tekst (`"sloop": "masz"`). **Nie potrzebujesz już plików `sloop_*.png` z Canvy.**
Brakuje czegoś → zatrzymaj się i podaj Anie listę braków.

### Etapy (S = `scripts/patrycja`)
| etap OM | co robisz | wynik |
|---|---|---|
| idea | brief: temat, jedna myśl, hook, hasło CTA | brief → **akceptacja Any** |
| script | `python S/prep_patrycja.py words W/src.mov W/words.json` → popraw literówki (IKZE, IKE, ZUS, OFE, PPK, kwoty cyframi), czasów nie ruszaj | words.json |
| scene_plan | `W/exclude.json` (co wyciąć) + szkic `plan.json` słowami (masthead od słowa X do Y, cytaty, kwoty, naklejki, CTA) | plan → **akceptacja Any** |
| assets | sprawdź pliki z planu (naklejki, fonty) | OK / braki |
| edit | `python S/cut.py W/src.mov W/words.json W --exclude W/exclude.json --no-zoom` | main.mov, words2.json, cut_plan.json |
| compose | `python S/prep_patrycja.py faces W/main.mov W/faces.json` (jeśli zgłosi brak detektora: najpierw `python S/prep_patrycja.py masks W/main.mov W/masks`, potem `faces ... W/masks`) → wpisz czasy do `W/plan.json` z `words2.json` → `python S/render_patrycja.py W` → `python S/compose_patrycja.py W projects/<id>/renders/final.mp4` | final.mp4 |
| publish | `python S/qc.py projects/<id>/renders/final.mp4 W/cut_plan.json W/words2.json W/plan_qc.json` → raport + `qc_sheet.jpg` do Any. **Nie publikujesz.** | **akceptacja Any** |

`--no-zoom` jest obowiązkowe – zbliżenia i układy robi `compose_patrycja.py`.
`render_patrycja.py` z ostrzeżeniami → popraw `plan.json`, usuń `W/back` i `W/front`, uruchom ponownie.

### `W/exclude.json` (czasy surowego nagrania)
`[[start, end, "powód"], ...]` – zerknięcia w notatki, zdublowane podejścia (zostaw ostatnie), przejęzyczenia, „yyy”, dygresje. Nie wycinaj niczego, co zmienia sens.

### `W/plan.json` (czasy z `words2.json`, czyli gotowej rolki)
```json
{
 "issue": "edukacja finansowa",
 "kicker": "kuźmiuk finanse",
 "headers": [
   {"t0":0.00,"t1":2.80,"text":"MASZ POLISĘ","after":"?"},
   {"t0":2.80,"t1":7.70,"text":"ILE","sloop":"masz","after":"?"},
   {"t0":7.70,"t1":9.60,"text":"CZY TO","sloop":"wystarczy","after":"?"}
 ],
 "highlights": [{"t0":3.76,"t1":4.21,"text":"Twoje"}],
 "quotes": [{"t0":7.73,"t1":9.55,"words":["polisa","z","banku","wystarczy"],"text":"Polisa z banku wystarczy?"}],
 "amounts": [{"t0":5.67,"t1":7.58,"words":["pięć","tysięcy","czterysta","złotych"],"text":"5 400 ZŁ *","label":"przykład"}],
 "footnote": "* przykład poglądowy",
 "stickers": [
   {"t0":0.6,"t1":1.8,"file":"stickers/kalkulator.png","x":740,"y":640,"w":210},
   {"t0":6.1,"t1":7.0,"emoji":"🪦","x":160,"y":700,"w":170},
   {"t0":10.2,"t1":11.5,"file":"stickers/pinezka.png","x":700,"y":540,"w":200,"outline":false}
 ],
 "grid_stickers": [{"t0":2.5,"t1":5.0,"files":["portfel_pusty.jpg","lupa.jpg"]}],
 "cta": {"t0":9.64,"t1":11.85,"text":"ANALIZA","type":"obserwuj","widget_scale":3.1,"widget_y":1010},
 "insta_sticker_w": 400,
 "layouts": []
}
```
Zasady:
- `words` w quotes/amounts = dokładnie te słowa z `words2.json`, które element zastępuje (nie ma pod nim zwykłego napisu).
- Masthead: tylko krótkie wprowadzenie + Sloop; ostatni masthead kończy się, gdy zaczyna się `cta`.
- Napisy generują się same (pole `captions` tylko do ręcznej poprawki podziału).
- Cytaty + wyróżnienia ≤ 4. Naklejki 4–6, `x`/`y` = lewy górny róg, obok twarzy.
- Układy dobierają się same (cytat → split, kwota → frame, start i CTA → cover). Wymuszenie: `"layouts":[{"t0":3.0,"t1":5.0,"layout":"grid"}]` (cover / frame / grid / split).
- `cta.type` = jedna z 5 animacji (patrz niżej). `cta.keyword` dla `komentarz`.

### Pełna automatyzacja z nagrania (TYLKO nazwa pliku)
Gdy Ana poda w komendzie TYLKO nazwę pliku wideo (np. `/patrycja film.mov`), przeanalizuj **całą transkrypcję od początku do końca** i:
0. **Analiza automatyczna:** uruchom `python .claude/skills/skill1/analyze.py work/words2.json work/analysis.json`. Dostajesz `analysis.suggested_plan`: 3 hooki/mastheady, cytat, kwoty (już z gwiazdką i przypisem) oraz CTA. Użyj tego jako bazy `plan.json` i pokaż podsumowanie.
1. **CTA:** wyłap z końcówki nagrania, do jakiego działania zachęca (`obserwuj` / `komentarz` ze słowem kluczowym / `wyslij` / `link w bio` / `zapisz`) i automatycznie przypisz odpowiednią z 5 animowanych grafik CTA (`cta.type`). Jeśli w nagraniu nie pada CTA, zaproponuj najlepiej pasujące.
2. **Kwoty:** wyłap wszystkie przykładowe kwoty i sam dodaj gwiazdkę oraz przypis „* przykład poglądowy” (`amounts` + `footnote`).
3. **Podsumowanie przed montażem:** w JEDNYM podsumowaniu przedstaw 3 mocne propozycje hooka/mastheadu, wybrany cytat/kluczowe zdanie, dobrane naklejki z bazy (przez `index.json`) oraz wykryte CTA – i **poczekaj na „OK”**, zanim wyrenderujesz wideo.

### 5 animowanych CTA (paleta marki + dźwięk)
| `cta.type` | animacja | dźwięk |
|---|---|---|
| `obserwuj` | przycisk „OBSERWUJ” zmieniający się w „OBSERWUJESZ ✓” | `follow` |
| `komentarz` | dymek, w którym wpisuje się słowo kluczowe (`cta.keyword`) | `pop` |
| `wyslij` | ikona samolociku IG, lekki wznoszący ruch | `whoosh` |
| `link_w_bio` | belka „LINK W BIO” ze strzałką przesuwającą się w prawo | `whoosh` |
| `zapisz` | zakładka/bookmark wypełniająca się od dołu | `pop` |

Implementacja: `overlay_magazine.html` → `ctaWidget()`. Kolory wyłącznie krem `#fffbef` + wino `#6e0000`.

### Naklejki – katalogowanie i hierarchia
- Foldery baz: `assets/stickers_ana/` i `assets/stickers_patrycja/` (każdy z `index.json`).
- `index.json` wpis: `{"file": "kalkulator.jpg", "opis": "...", "slowa": ["kalkulator","liczyć","koszt"], "klimat": "quiet luxury"}`.
- Wybór: najpierw `stickers/` w projekcie, potem `assets/stickers_patrycja/` (dopasowanie po `slowa`), na końcu darmowe bazy (Pexels / Wikimedia Commons) – tylko realne fotografie quiet luxury / minimalist / warm beige & brown. Zakaz clipartów, kreskówek, ikon i neonów.
- Zawsze renderuj jako pełny kadr z `border-radius: 24px` + `box-shadow: 0 10px 20px rgba(80,55,40,0.25)` + `3px solid #fffbef`. **Bez `rembg`.**

### Sprzątanie po akceptacji
Gdy Ana napisze **„akceptuję”** (lub **„posprzątaj”**), usuń surowe nagranie wideo z tej rolki oraz ciężkie foldery robocze (`work/`, `masks/`, `back/`, `front/`, `main.mov`). **Nigdy** nie usuwaj plików z `assets/`, `fonts/`, `skills/`, `scripts/` ani gotowego `projects/<id>/renders/final.mp4` (chyba że Ana wyraźnie o to poprosi).

## Poprawki Any z 06.12.2026 (rolka IKZE) - stosuj domyslnie
- Powtorzone fragmenty z dubla tnij (np. "Mowie o IKZE" raz).
- Kwoty i dwa zdjecia na dole (grid) pojawiaja sie ~0,12 s PRZED slowem, nigdy pozniej.
- plan.json: `no_split: true` (split tylko przy cytacie i w `keep_split`), `grid_only_stickers: true` (grid tylko w zakresach `grid_stickers`), `cut_at: [t,...]` (dodatkowe ciecia ukladu), `transitions: [{t,dur,prev,flash}]` (przenikanie + cieply rozblysk, do tego whoosh w `extra_sfx`) np. przed "Dziala to tak".
- Napisy zgodne z mowa i dokladnie w momencie wypowiedzi: `align_words.py` rozklada slowa wg sylab i przyciaga granice do minimow energii.
- Montaz przy malej pamieci: `cut_lowmem.py` zamiast etapu ffmpeg w cut.py.
- Wiecej bordo: naglowki, ramki 6-7 px, kwoty/cytaty na bordowych kartach, mocne slowa jako podpis na bordowym pudelku.
