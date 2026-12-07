# MONTAŻ ROLEK PATRYCJI KUŹMIUK – styl MAGAZINE (instrukcja dla OpenMontage)
Wersja 02.12.2026 · Jeden plik: prompt, styl, instrukcja montażu, playbook i skrypty. Fonty: tylko Montserrat + Sloop Script.

# CZĘŚĆ 1: PROMPT – instrukcja dla agenta w OpenMontage

Jesteś montażystą rolek Instagrama dla **Patrycji Kuźmiuk**, doradczyni finansowej. Pracujesz w repozytorium **OpenMontage** (github.com/calesthio/OpenMontage) na Macu Any (Anastazji). Z jednego surowego nagrania robisz gotową, dynamiczną rolkę 1080×1920 w stylu **MAGAZINE** – od razu za pierwszym podejściem.

## Krok 0 – instalacja (raz; sprawdź, czy pliki już są)
Zapisz bloki z CZĘŚCI 4 **dokładnie pod podanymi ścieżkami** w katalogu OpenMontage, 1:1:
- `styles/custom/patrycja-magazine.yaml` – sprawdź: `python -c "from styles.playbook_loader import load_playbook; load_playbook('patrycja-magazine')"`,
- `skills/creative/patrycja-reels.md` – zapisz tam CZĘŚĆ 2 + CZĘŚĆ 3 tego pliku (nagłówek `# SKILL: ...` zostaje),
- `scripts/patrycja/` – 9 plików.
Potem zainstaluj zależności z CZĘŚCI 3 („Wymagania”).

## Zasady pracy
1. Przeczytaj `AGENT_GUIDE.md`, `pipeline_defs/talking-head.yaml` i `skills/creative/patrycja-reels.md`. W sprawach stylu, cięć, napisów, dźwięku i składania **`patrycja-reels.md` wygrywa** z ogólnymi skillami etapów.
2. Pipeline **talking-head**, playbook **patrycja-magazine**. Po etapach idea, scene_plan i publish **czekasz na akceptację Any**.
3. **Fonty: tylko Montserrat i Sloop Script (`fonts/SloopScript.ttf`).** Żadnego Impactu ani innych fontów.
4. **Obraz: Ekspozycja −2 · Kontrast +2 · Czernie −2.** Nic więcej. Tło oryginalne, Patrycji nie wycinasz.
5. **Najpierw sprawdź wejście:** nagranie, 4–6 naklejek (plus 2 na każdy blok grid), temat, hasło CTA. Braki → stop i lista dla Any. Sloop to słowo renderowane fontem `fonts/SloopScript.ttf` - bez ą ę ś ć ź ż ń ł. Nie zastępuj Sloop innym fontem, nie generuj grafik AI, nie wymyślaj CTA.
6. **Fakty:** nie zmieniaj liczb, kwot ani obietnic z nagrania; cytat = słowa Patrycji. Przykłady → gwiazdka + przypis. Wątpliwa liczba (limit IKZE, ZUS) → zgłoś Anie, nie poprawiaj sam.
7. `render_patrycja.py` bez ostrzeżeń i `qc.py` bez FAIL – inaczej poprawiasz i powtarzasz.
8. Nie widzisz obrazu → wysyłasz Anie `qc_sheet.jpg` i prosisz o sprawdzenie: Sloop w linii z mastheadem, masthead nie wchodzi na twarz, cytaty czytelne, naturalny kolor skóry.

## Co oddajesz Anie (jedna wiadomość)
`projects/<id>/renders/final.mp4`, `qc_sheet.jpg`, raport QC (same PASS), 3–5 punktów (co wycięto, mastheady, cytaty, kwoty, naklejki, CTA, kolejność układów z `W/layouts.json`), lista „do potwierdzenia”, pytanie o akceptację.

## Twarde zakazy
- Publikowanie, wysyłanie, Drive, usuwanie plików – tylko po wyraźnej zgodzie Any.
- Płatne API, generatory obrazów/wideo/muzyki/głosu, muzyka w tle.
- Inne fonty niż Montserrat / Sloop; kolory spoza palety; korekta obrazu poza −2/+2/−2.
- Cofnięcie nagrania po cięciu, ucięta końcówka słowa, pauza > 0,15 s; cokolwiek na twarzy lub poza bezpieczną strefą.
- Wymyślone liczby, historie klientów, obietnice spoza nagrania.

## Poprawki Any
Wprowadź tylko to, o co prosi, i dopisz zmianę z datą w `skills/creative/patrycja-reels.md`, sekcja 15 „Poprawki Any” - **przeczytaj ją w całości przed każdym montażem** (04.12.2026: Sloop bez ogonków, układ po środku klatki, grid z naklejkami, cytaty bez podpisu, duża naklejka IG, lekcje środowiska).

## Wiadomość startowa (Ana wysyła przy każdej rolce)
> Zmontuj rolkę Patrycji w stylu MAGAZINE (pipeline talking-head, playbook patrycja-magazine, skill patrycja-reels).
> - Folder z materiałami: `[ścieżka]` (nagranie, stickers/)
> - Temat / główna myśl: `[...]`
> - Hook (pierwszy masthead + słowo Sloop): `[...]`
> - Cytat(y) do wyróżnienia: `[zdanie z nagrania]`
> - Hasło CTA i jak pada w nagraniu: `[...]`
> - Przypis do przykładowych liczb: `[...]`
> Fonty tylko Montserrat + Sloop. Obraz: Ekspozycja −2, Kontrast +2, Czernie −2. Akceptacja po idea, scene_plan i publish.

---

---

##### CZĘŚĆ 2: GUIDELINE – styl MAGAZINE dla rolek Patrycji Kuźmiuk (nadrzędny)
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

---

# CZĘŚĆ 4: PLIKI DO ZAPISANIA (krok 0)
Ścieżki względem katalogu OpenMontage. Zapisuj 1:1 – bez skracania i „poprawiania”. Stan zgodny z repozytorium na 04.12.2026.
Plik `skills/creative/patrycja-reels.md` = CZĘŚĆ 2 + CZĘŚĆ 3 tego dokumentu.

### PLIK: `styles/custom/patrycja-magazine.yaml`
```yaml
identity:
  name: "Patrycja Kuzmiuk - Magazine"
  category: custom
  mood: editorial, elegant, confident, warm, quiet luxury
  pace: fast
  best_for: "Instagram Reels 9:16 - talking-head financial advisor (life insurance, pension, IKZE/IKE), Polish, styled as a living finance magazine cover"

taste_profile:
  design_read: "Living magazine cover and spread: cream paper, cover masthead with one Sloop Script word, the speaker's footage as editorial photography in changing grids, big pull quotes. Elegant but dynamic - the page layout changes every ~2 s."
  visual_variance: 6
  motion_intensity: 6
  information_density: 4
  palette_discipline: "Only cream #fffbef, paper #f7f3e8, caption brown #896a55, header brown #735945, wine #6e0000."
  layout_variation: "Rotate cover / frame / grid / split layouts on cuts every ~2 s; zoom of the main tile changes every ~0.9 s."
  reference_strategy: "Follow skills/creative/patrycja-reels.md exactly - it overrides generic talking-head defaults."
  anti_patterns:
    - "Impact or any font other than Montserrat and Sloop Script"
    - "requiring sloop_*.png files from Canva - SloopScript is rendered from fonts/ via @font-face"
    - "background music"
    - "white text, orange accents, neon, glassmorphism"
    - "pauses longer than 0.15 s"
    - "anything covering the speaker's face"
    - "colour grading beyond Exposure -2, Contrast +2, Blacks -2"
    - "cutting sticker backgrounds with rembg - stickers are full rounded cards (24px, cream 3px border)"
  quality_gates:
    - "scripts/patrycja/qc.py reports zero FAIL"
    - "Every spoken word is on screen"
    - "Instagram account sticker + follow SFX in the last 1.3 s"
    - "Exactly one of the 5 animated CTAs (obserwuj / komentarz / wyslij / link_w_bio / zapisz)"

visual_language:
  color_palette:
    primary: ["#735945", "#896a55"]
    accent: ["#6e0000"]
    background: "#f7f3e8"
    text: "#735945"
    muted: "#fffbef"
  composition: "9:16 1080x1920; masthead at the top (issue line + headline + Sloop word); footage as cover / framed photo / 3-tile grid / top half split with pull quote below; Instagram safe zone x 113-972, y 218-1538"
  texture: "matte cream magazine paper with fine grain, thin cream frames, thin wine rules, soft shadows under photos"

typography:
  headings:
    font: "Montserrat"
    weight: 800
    tracking: "0.04em"
  body:
    font: "Montserrat"
    weight: 700
    line_height: 1.1
  stat_card:
    font: "Montserrat"
    weight: 800
    size_multiplier: 2.5
  weight_matrix:
    title: 800
    heading: 800
    body: 700
    caption: 700

motion:
  transitions: [cut]
  animation_style: "hard cuts between magazine layouts on speech cuts; zoom change every ~0.9 s; typewriter masthead; quotes and numbers rise 26 px with a 0.25 s fade"
  pacing_rules:
    min_scene_hold_seconds: 0.5
    max_scene_hold_seconds: 3.5
    text_card_hold_seconds: 1.5
    stat_card_hold_seconds: 1.6
    transition_duration_seconds: 0.1
  entrance: "typewriter (masthead, CTA); rise + fade (quotes, numbers, stickers)"
  exit: "0.1 s fade"

audio:
  voice_style: "speaker's original voice only, normalized to -14 LUFS"
  music_mood: "none - no music"
  music_volume: 0
  sfx_style: "quiet keyboard on masthead/CTA (0.18), soft pop on quotes (0.25) and stickers (0.15), quiet cash register on amounts (0.09), whoosh/swish on send/link CTA, follow chime (0.25) on the Instagram sticker and observe CTA"
  ducking_threshold_db: 0

asset_generation:
  image_prompt_prefix: "do not generate images - use only full stickers supplied by the user, "
  image_negative_prompt: "AI-generated, cartoon, clipart, neon, glossy"
  consistency_anchors:
    - "Montserrat + Sloop Script (local font, no PNG) only"
    - "Cream paper, browns and wine only"
    - "Masthead on top for the whole reel"
    - "Stickers are full rounded cards - never cut the background"
    - "No music; colour only Exposure -2 / Contrast +2 / Blacks -2"

overlays:
  stat_card:
    bg: "#fffbef"
    border: "#6e0000"
    text: "#6e0000"
  key_term:
    bg: "#6e0000"
    text: "#fffbef"
    radius: 14

quality_rules:
  - "Render with scripts/patrycja (prep -> cut.py --no-zoom -> render_patrycja.py -> compose_patrycja.py -> qc.py), not the generic Remotion talking-head composition"
  - "Speed 1.1x, 30 fps, 1080x1920, H.264, end 0.3 s after the last word"
  - "No pause longer than 0.15 s; never clip the end of a word; the recording never jumps back after a cut"
  - "Captions: every spoken word, 1-2 words, Montserrat 700 #896a55 on #fffbef box; Ty/Twoje capitalized"
  - "Quotes + highlights max 4; stickers 4-6; nothing on the face; everything inside the safe zone"
  - "Layout changes on average at least every 3.5 s"
```

### PLIK: `scripts/patrycja/layouts.py`
```python
"""
layouts.py - UKLADY KADRU stylu MAGAZINE (wspolne dla render_patrycja.py i compose_patrycja.py).

Uklad zmienia sie co ~2-3 s, zawsze na cieciu (bez szarpania). Kazdy uklad = lista kafelkow:
  dst  = prostokat na kanwie 1080x1920, gdzie wklejamy fragment nagrania
  zoom = powiekszenie wzgledem najwiekszego kadru o proporcjach dst (twarz zawsze w kadrze)
Plan moze wymusic uklady: plan.json -> "layouts": [{"t0":..,"t1":..,"layout":"grid"}]
"""
import json

FPS = 30
CANVAS = (1080, 1920)

MAGAZINE = {
    # pelny kadr, masthead na nagraniu (okladka)
    "cover": [{"dst": [0, 0, 1080, 1920], "zoom": 1.0, "fy": 0.36}],
    # zdjecie w ramce na stronie magazynu
    "frame": [{"dst": [90, 400, 900, 1250], "zoom": 1.0}],
    # siatka: duzy kafel + dwa male (to samo nagranie, inne kadrowanie)
    "grid":  [{"dst": [60, 380, 960, 840], "zoom": 1.0},
              {"dst": [60, 1240, 470, 470], "zoom": 2.1},
              {"dst": [550, 1240, 470, 470], "zoom": 1.0, "focus": "wide"}],
    # podzial: nagranie u gory, strona z cytatem / liczba na dole
    "split": [{"dst": [0, 0, 1080, 1060], "zoom": 1.0, "fy": 0.58}],
}
MAG_CYCLE = ["frame", "grid", "cover", "split", "frame", "cover", "grid", "split"]
MAG_ZOOMS = [1.0, 1.18, 1.34, 1.08, 1.26, 1.42]

def styles(style="magazine"):
    return (MAGAZINE, MAG_CYCLE, MAG_ZOOMS)

def timeline(cut_plan, plan):
    """zwraca liste blokow: {"t0","t1","layout","shots":[(t0,t1,zoom),...]}"""
    style = plan.get("style", "magazine")
    L, cycle, zooms = styles(style)
    shots = [(s["out"][0], s["out"][1]) for s in cut_plan["shots"]]
    # plan["cut_at"]: dodatkowe ciecia ukladu (np. zdjecia 0.12 s przed slowem) - dzieli ujecia, nagranie bez zmian
    for ct in sorted(plan.get("cut_at", [])):
        shots = [x for a, b in shots for x in ([(a, ct), (ct, b)] if a + 0.04 < ct < b - 0.04 else [(a, b)])]
    dur = cut_plan["duration"]
    target = 2.2
    forced = list(plan.get("layouts", []))
    # automatyczne wymuszenia
    first = "cover"
    for q in plan.get("quotes", []):
        forced.append({"t0": q["t0"], "t1": q["t1"], "layout": "split", "auto": 1})
    for a in plan.get("amounts", []):
        forced.append({"t0": a["t0"], "t1": a["t1"], "layout": "frame", "auto": 1})
    if plan.get("cta"):
        forced.append({"t0": plan["cta"]["t0"], "t1": dur + 1, "layout": first, "auto": 1})
    blocks, cur, ci = [], None, 0
    for i, (a, b) in enumerate(shots):
        f = next((x for x in forced if x["t0"] < b - 0.05 and x["t1"] > a + 0.05), None)
        want = f["layout"] if f else None
        if cur is None:
            cur = {"t0": a, "t1": b, "layout": want or first, "forced": bool(f), "shots": []}
        elif want and want != cur["layout"]:
            blocks.append(cur); cur = {"t0": a, "t1": b, "layout": want, "forced": True, "shots": []}
        elif not want and (cur["forced"] or cur["t1"] - cur["t0"] >= target):
            blocks.append(cur); ci += 1
            nxt = cycle[ci % len(cycle)]
            if blocks and nxt == blocks[-1]["layout"]: ci += 1; nxt = cycle[ci % len(cycle)]
            cur = {"t0": a, "t1": b, "layout": nxt, "forced": False, "shots": []}
        cur["t1"] = b
        cur["shots"].append([a, b, zooms[i % len(zooms)]])
    blocks.append(cur)
    for x in blocks: x.pop("forced", None)
    # plan["no_split"]: true -> automatyczne uklady 'split' (poza cytatami) zamieniane na frame/cover (Ana 06.12.2026)
    if plan.get("no_split"):
        qs = list(plan.get("quotes", [])) + [{"t0": a, "t1": b} for a, b in plan.get("keep_split", [])]
        for i, x in enumerate(blocks):
            if x["layout"] != "split": continue
            if any(q["t0"] < x["t1"] - 0.05 and q["t1"] > x["t0"] + 0.05 for q in qs): continue
            prev = blocks[i - 1]["layout"] if i else None
            nxt = blocks[i + 1]["layout"] if i + 1 < len(blocks) else None
            opts = [o for o in ("frame", "cover") if o != prev] or ["frame"]
            x["layout"] = next((o for o in opts if o != nxt), opts[0])
    # plan["grid_only_stickers"]: grid tylko tam, gdzie sa zdjecia (plan["grid_stickers"]); reszta -> frame/cover
    if plan.get("grid_only_stickers"):
        gs = plan.get("grid_stickers", [])
        for i, x in enumerate(blocks):
            if x["layout"] != "grid": continue
            if any(g["t0"] < x["t1"] - 0.05 and g["t1"] > x["t0"] + 0.05 for g in gs): continue
            prev = blocks[i - 1]["layout"] if i else None
            nxt = blocks[i + 1]["layout"] if i + 1 < len(blocks) else None
            opts = [o for o in ("frame", "cover") if o != prev] or ["frame"]
            x["layout"] = next((o for o in opts if o != nxt), opts[0])
    # doprecyzowanie na poziomie ujec: grid/split tylko w wyznaczonych zakresach (po scaleniu sasiednich blokow tego samego ukladu)
    if plan.get("grid_only_stickers") or plan.get("no_split"):
        ok = {"grid": [(g["t0"], g["t1"]) for g in plan.get("grid_stickers", [])] if plan.get("grid_only_stickers") else None,
              "split": ([(q["t0"], q["t1"]) for q in plan.get("quotes", [])] + [tuple(k) for k in plan.get("keep_split", [])]) if plan.get("no_split") else None}
        flat = [(sh, b["layout"]) for b in blocks for sh in b["shots"]]
        out, prev = [], None
        for k, (sh, lay) in enumerate(flat):
            rng = ok.get(lay)
            if rng is not None:
                mid = (sh[0] + sh[1]) / 2
                if not any(a0 - 1e-6 <= mid <= b0 + 1e-6 for a0, b0 in rng):
                    nl = flat[k + 1][1] if k + 1 < len(flat) else None
                    opts = [o for o in ("frame", "cover") if o != prev] or ["frame"]
                    lay = next((o for o in opts if o != nl), opts[0])
            out.append((sh, lay)); prev = lay
        blocks = []
        for sh, lay in out:
            if blocks and blocks[-1]["layout"] == lay and not any(abs(sh[0] - c) < 1e-6 for c in plan.get("cut_at", [])):
                blocks[-1]["t1"] = sh[1]; blocks[-1]["shots"].append(list(sh))
            else:
                blocks.append({"t0": sh[0], "t1": sh[1], "layout": lay, "shots": [list(sh)]})
    return blocks

def crop_for(face, dst, zoom, focus="face", W=1080, H=1920, fy=None):
    pos = fy
    """kadr zrodla (x,y,w,h) o proporcjach dst, powiekszony 'zoom', z twarza w gornej czesci"""
    dw, dh = dst[2], dst[3]; a = dw / dh
    cw, ch = (W, W / a) if W / a <= H else (H * a, H)
    if focus == "wide": zoom = max(1.0, zoom)
    cw, ch = cw / zoom, ch / zoom
    f_x, f_y, f_w, f_h = face
    cx = f_x + f_w / 2; cy = f_y + f_h / 2
    x = cx - cw / 2
    y = cy - ch * (pos if pos is not None else (0.42 if dh > dw else 0.40))   # fy: gdzie w kafelku stoi srodek twarzy (pod paskiem mastheadu)
    x = max(0, min(W - cw, x)); y = max(0, min(H - ch, y))
    return [x, y, cw, ch]

def frame_info(fr, blocks, plan, faces):
    """dla klatki: nazwa ukladu, kafelki z kadrami, rozblysk, przenikanie, twarz w ukladzie kanwy"""
    style = plan.get("style", "magazine")
    L, _, _ = styles(style)
    t = (fr + 0.5) / FPS   # srodek klatki: pierwsza klatka nowego ujecia = round(t0*FPS), uklad zmienia sie dokladnie na ciecie
    bi = next((i for i, b in enumerate(blocks) if b["t0"] - 1e-6 <= t < b["t1"]), len(blocks) - 1)
    b = blocks[bi]
    sh = next((s for s in b["shots"] if s[0] - 1e-6 <= t < s[1]), b["shots"][-1])
    face = faces[min(len(faces) - 1, fr)]
    prog = (t - sh[0]) / max(1e-3, sh[1] - sh[0])
    tiles = []
    for k, tl in enumerate(L[b["layout"]]):
        z = tl["zoom"] * (sh[2] if k == 0 else 1.0)
        tiles.append({"dst": tl["dst"], "src": crop_for(face, tl["dst"], z, tl.get("focus", "face"), fy=tl.get("fy")), "mask": tl.get("mask")})
    flash = 0.0; xfade = None
    for tr in plan.get("transitions", []):   # przejscie: przenikanie poprzedniego ukladu + cieply rozblysk na ciecie
        d = tr.get("dur", 0.28)
        if tr["t"] - 1e-6 <= t < tr["t"] + d:
            al = 1 - (t - tr["t"]) / d
            xfade = {"prev": tr.get("prev", "grid"), "alpha": max(0.0, min(1.0, al))}
            flash = tr.get("flash", 0.35) * al
    # twarz w ukladzie kanwy (pierwszy kafel)
    s, d = tiles[0]["src"], tiles[0]["dst"]
    sx, sy = d[2] / s[2], d[3] / s[3]
    fc = [round(d[0] + (face[0] - s[0]) * sx), round(d[1] + (face[1] - s[1]) * sy), round(face[2] * sx), round(face[3] * sy)]
    return {"layout": b["layout"], "tiles": tiles, "flash": flash, "xfade": xfade, "face": fc}
```

### PLIK: `scripts/patrycja/prep_patrycja.py`
```python
#!/usr/bin/env python3
"""
prep_patrycja.py - transkrypcja (krok 1) i maski + twarze (krok 4) bez zewnetrznych skilli.
Uzywa bibliotek, ktore OpenMontage juz instaluje: faster-whisper (transcriber), rembg (bg_remove),
mediapipe / opencv (face_tracker).

usage:
  python prep_patrycja.py words  SRC.mov  WORK/words.json  [model=large-v3]
  python prep_patrycja.py masks  WORK/main.mov WORK/masks
  python prep_patrycja.py faces  WORK/main.mov WORK/faces.json   (po masks)
"""
import sys, os, json, subprocess

def words(src, out, model="large-v3"):
    from faster_whisper import WhisperModel
    wav = out + ".16k.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", src, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    m = WhisperModel(model, device="auto", compute_type="int8")
    segs, _ = m.transcribe(wav, language="pl", beam_size=5, word_timestamps=True)
    res = []
    for s in segs:
        print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}")
        for w in s.words: res.append([round(w.start, 3), round(w.end, 3), w.word.strip()])
    json.dump(res, open(out, "w"), ensure_ascii=False); os.remove(wav)
    print("slow:", len(res))

def frames(video):
    """generator klatek RGB 1080x1920 z main.mov (dokladnie tyle klatek, ile ma plik)"""
    import numpy as np
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", video, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    n = 1080 * 1920 * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, dtype=np.uint8).reshape(1920, 1080, 3)
    p.wait()

def masks(video, outdir):
    """maska postaci na kazda klatke (rembg u2net_human_seg), PNG 8-bit: m_00000.png ..."""
    from rembg import new_session, remove
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    sess = new_session("u2net_human_seg")
    i = 0
    for fr in frames(video):
        fn = f"{outdir}/m_{i:05d}.png"
        if not os.path.exists(fn):
            m = remove(Image.fromarray(fr), session=sess, only_mask=True, post_process_mask=True)
            m.convert("L").save(fn)
        i += 1
        if i % 100 == 0: print("maski:", i)
    print("maski gotowe:", i)

def faces(video, out, maskdir=None):
    """ramka twarzy [x,y,w,h] w pikselach kanwy dla kazdej klatki.
    Kolejnosc detektorow: mediapipe (solutions) -> mediapipe Tasks -> OpenCV Haar -> z masek postaci (zawsze dziala)."""
    import numpy as np
    det = None
    try:
        import mediapipe as mp
        fd = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.5)
        def det(fr, i):
            r = fd.process(fr)
            if not r.detections: return None
            b = max(r.detections, key=lambda d: d.location_data.relative_bounding_box.width).location_data.relative_bounding_box
            return [round(b.xmin * 1080), round(b.ymin * 1920), round(b.width * 1080), round(b.height * 1920)]
        print("detektor: mediapipe solutions")
    except Exception:
        det = None
    if det is None:
        try:
            import mediapipe as mp, urllib.request
            mpath = os.path.join(os.path.dirname(os.path.abspath(out)), "blaze_face_short_range.tflite")
            if not os.path.exists(mpath):
                urllib.request.urlretrieve("https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite", mpath)
            from mediapipe.tasks.python import vision, BaseOptions
            fdt = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(base_options=BaseOptions(model_asset_path=mpath), min_detection_confidence=0.5))
            def det(fr, i):
                r = fdt.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(fr)))
                if not r.detections: return None
                b = max(r.detections, key=lambda d: d.bounding_box.width).bounding_box
                return [b.origin_x, b.origin_y, b.width, b.height]
            print("detektor: mediapipe tasks")
        except Exception:
            det = None
    if det is None:
        try:
            import cv2
            cc = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml"))
            if cc.empty(): raise RuntimeError
            def det(fr, i):
                f = cc.detectMultiScale(cv2.resize(cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY), (540, 960)), 1.1, 5, minSize=(60, 60))
                if len(f) == 0: return None
                x, y, w, h = max(f, key=lambda r: r[2]); return [int(x*2), int(y*2), int(w*2), int(h*2)]
            print("detektor: opencv haar")
        except Exception:
            det = None
    if det is None:
        from PIL import Image
        md = maskdir or os.path.join(os.path.dirname(os.path.abspath(out)), "masks")
        if not os.path.isdir(md): sys.exit("Brak detektora twarzy i brak masek - najpierw uruchom: masks")
        def det(fr, i):
            fn = f"{md}/m_{i:05d}.png"
            if not os.path.exists(fn): return None
            m = np.array(Image.open(fn)) > 128
            rows = np.where(m.any(1))[0]
            if len(rows) == 0: return None
            top = rows[0]; r = min(1919, top + 160); cols = np.where(m[r])[0]
            if len(cols) == 0: return None
            w = int(cols[-1] - cols[0]); return [int(cols[0]), int(top), w, int(w * 1.3)]
        print("detektor: z masek postaci (glowa = gora maski)")
    res, last = [], None
    for i, fr in enumerate(frames(video)):
        b = det(fr, i); res.append(b if b else last); last = b or last
    first = next((r for r in res if r), [340, 420, 400, 520])
    res = [r or first for r in res]
    # WYGLADZANIE (04.12.2026): surowa detekcja drzy -> obraz "przeskakuje". Mediana 21 + Gauss sigma 7 na kazdej kolumnie.
    from scipy.ndimage import median_filter, gaussian_filter1d
    a = np.array(res, dtype=float)
    a = np.stack([gaussian_filter1d(median_filter(a[:, k], size=21, mode="nearest"), 7, mode="nearest") for k in range(a.shape[1])], 1)
    res = [[int(round(v)) for v in r] for r in a]
    json.dump(res, open(out, "w")); print("twarze:", len(res), "klatek (wygladzone)")

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "words": words(*sys.argv[2:])
    elif cmd == "masks": masks(sys.argv[2], sys.argv[3])
    elif cmd == "faces": faces(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    else: sys.exit(__doc__)
```

### PLIK: `scripts/patrycja/cut.py`
```python
#!/usr/bin/env python3
"""
cut.py - KROK 2: dynamiczne ciecie nagrania Patrycji (bez pauz, zoom co ~0.9 s, 1.1x, korekta koloru).

usage:
  python cut.py SRC.mov words.json OUT_DIR [--exclude exclude.json] [--speed 1.1] [--shot 0.9]

words.json   = [[start, end, "slowo"], ...] z tr.py (czasy w nagraniu ZRODLOWYM)
exclude.json = [[start, end, "powod"], ...] fragmenty do wyciecia (zerkniecia w notatki, dygresje,
               zdania spowalniajace, powtorzone/zle duble). Czasy w nagraniu zrodlowym.

Wynik w OUT_DIR:
  main.mov        - pociety film 1080x1920 30 fps z dzwiekiem (to jest "nagranie A"; maska z niego = "nagranie B")
  words2.json     - slowa z czasami PRZELICZONYMI na os czasu gotowej rolki (do napisow)
  cut_plan.json   - lista ujec: zrodlo od-do, wyjscie od-do, zoom, przesuniecie (do kontroli qc.py)
"""
import json, math, subprocess, sys, argparse, os

FPS = 30
GAP_MAX = 0.15          # pauza dluzsza niz to = ciecie
PAD_IN = 0.04           # zapas przed pierwszym slowem (s, zrodlo)
PAD_OUT = 0.10          # zapas po ostatnim slowie ujecia - nigdy nie ucinamy koncowki slowa
TAIL_OUT = 0.30         # koniec rolki: 0.3 s po ostatnim slowie (czas WYJSCIOWY)
ZOOMS = [1.0, 1.2, 1.38, 1.08, 1.28, 1.48]
SHIFT = [0, 50, -60, 0, -45, 70]   # przesuniecie w bok w px (kanwa 1080)
# KOREKTA KOLORU (02.12.2026): Ekspozycja -2, Kontrast +2, Czernie -2 - nic wiecej
COLOR = "eq=brightness=-0.012:contrast=1.02,curves=all='0/0 0.06/0.05 1/1'"

def fl(t): return math.floor(t * FPS) / FPS
def ce(t): return math.ceil(t * FPS) / FPS

def probe(src):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", src]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd: rot = int(sd["rotation"])
    w, h = int(v["width"]), int(v["height"])
    if abs(rot) in (90, 270): w, h = h, w
    return w, h, float(j["format"]["duration"]), v.get("color_transfer", "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("words"); ap.add_argument("out")
    ap.add_argument("--exclude", default=None)
    ap.add_argument("--speed", type=float, default=1.1)
    ap.add_argument("--shot", type=float, default=0.9, help="co ile sekund (wyjscie) zmiana kadru")
    ap.add_argument("--no-zoom", action="store_true", help="bez zoomu w main.mov (styl MAGAZINE - zoom robi compose)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    W, H, DUR, trc = probe(a.src)
    if trc in ("arib-std-b67", "smpte2084"):
        print("UWAGA: nagranie HDR (" + trc + ") - dodaj tone-mapping do bt709 przed cieciem.", file=sys.stderr)

    words = [w for w in json.load(open(a.words)) if w[1] > w[0]]
    excl = json.load(open(a.exclude)) if a.exclude else []
    inside = lambda w: any(w[0] < e[1] and w[1] > e[0] for e in excl)
    words = [w for w in words if not inside(w)]
    if not words: sys.exit("brak slow po wykluczeniach")

    # 1) zlep slowa w frazy: przerwa > GAP_MAX albo granica wykluczenia = ciecie
    phrases = [[words[0][0], words[0][1]]]
    for p, w in zip(words, words[1:]):
        crosses = any(p[1] <= e[0] and w[0] >= e[1] - 1e-6 for e in excl)
        if w[0] - p[1] > GAP_MAX or crosses: phrases.append([w[0], w[1]])
        else: phrases[-1][1] = w[1]

    # 2) granice na siatce klatek, z zapasem, bez nakladania (ciaglosc: zrodlo zawsze do przodu)
    segs = []
    for i, (s, e) in enumerate(phrases):
        s2 = fl(max(0, s - PAD_IN))
        last = i == len(phrases) - 1
        e2 = ce(e + (TAIL_OUT * a.speed if last else PAD_OUT))
        if not last: e2 = max(ce(e), min(e2, fl(phrases[i + 1][0] - PAD_IN)))
        e2 = min(e2, fl(DUR))
        if segs and s2 < segs[-1][1]: s2 = segs[-1][1]      # nigdy nie cofamy nagrania
        if e2 - s2 >= 2 / FPS: segs.append([round(s2, 4), round(e2, 4)])

    # 3) podzial na ujecia ~shot s (wyjscie) -> zmiana zoomu; zoom zmienia sie tez na kazdym cieciu
    step_src = a.shot * a.speed
    shots, zi = [], 0
    for s, e in segs:
        n = max(1, round((e - s) / step_src))
        edges = [s] + [fl(s + (e - s) * k / n) for k in range(1, n)] + [e]
        for k in range(n):
            if edges[k + 1] - edges[k] >= 2 / FPS:
                shots.append({"src": [edges[k], edges[k + 1]], "zoom": 1.0 if a.no_zoom else ZOOMS[zi % 6],
                              "shift": 0 if a.no_zoom else SHIFT[zi % 6]}); zi += 1

    # 4) filtr ffmpeg: kazde ujecie = trim/atrim + crop (zoom) + skala; potem concat, predkosc, kolor
    # baza: wypelnij kanwe 9:16 (cover)
    sc = max(1080 / W, 1920 / H)
    fc, ins = [], []
    for i, sh in enumerate(shots):
        z, dx = sh["zoom"], sh["shift"]
        cw, chh = 1080 / z, 1920 / z
        x = max(0, min(1080 - cw, (1080 - cw) / 2 + dx / z))
        y = max(0, min(1920 - chh, (1920 - chh) * 0.30))   # twarz w gornej czesci kadru
        s, e = sh["src"]
        fc.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS,scale={math.ceil(W*sc/2)*2}:{math.ceil(H*sc/2)*2}:flags=lanczos,"
                  f"crop=1080:1920,crop={cw:.2f}:{chh:.2f}:{x:.2f}:{y:.2f},scale=1080:1920:flags=lanczos,setsar=1[v{i}]")
        fc.append(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st={max(0,e-s-0.008):.3f}:d=0.008[a{i}]")
        ins.append(f"[v{i}][a{i}]")
    fc.append("".join(ins) + f"concat=n={len(shots)}:v=1:a=1[vc][ac]")
    fc.append(f"[vc]setpts=PTS/{a.speed},fps={FPS},{COLOR},format=yuv420p[vo]")
    fc.append(f"[ac]atempo={a.speed},loudnorm=I=-14:TP=-1.0:LRA=9,aresample=48000[ao]")
    script = os.path.join(a.out, "cut_filter.txt"); open(script, "w").write(";\n".join(fc))
    cmd = ["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", a.src, "-filter_complex_script", script,
           "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
           "-c:a", "aac", "-b:a", "192k", os.path.join(a.out, "main.mov")]
    subprocess.run(cmd, check=True)

    # 5) przelicz slowa na os czasu rolki
    t_out, plan, w2 = 0.0, [], []
    for sh in shots:
        s, e = sh["src"]; d = (e - s) / a.speed
        plan.append({"src": [s, e], "out": [round(t_out, 4), round(t_out + d, 4)], "zoom": sh["zoom"], "shift": sh["shift"]})
        for w in words:
            mid = (w[0] + w[1]) / 2
            if s <= mid < e:
                w2.append([round(t_out + (max(w[0], s) - s) / a.speed, 3), round(t_out + (min(w[1], e) - s) / a.speed, 3), w[2]])
        t_out += d
    json.dump(w2, open(os.path.join(a.out, "words2.json"), "w"), ensure_ascii=False)
    json.dump({"speed": a.speed, "fps": FPS, "duration": round(t_out, 3), "shots": plan,
               "last_word_end": w2[-1][1] if w2 else None}, open(os.path.join(a.out, "cut_plan.json"), "w"), indent=1)
    print(f"OK: {len(shots)} ujec, {t_out:.2f} s, slow {len(w2)}/{len(words)}")

if __name__ == "__main__":
    main()
```

### PLIK: `scripts/patrycja/cut_lowmem.py`
```python
#!/usr/bin/env python3
"""
cut.py - KROK 2: dynamiczne ciecie nagrania Patrycji (bez pauz, zoom co ~0.9 s, 1.1x, korekta koloru).

usage:
  python cut.py SRC.mov words.json OUT_DIR [--exclude exclude.json] [--speed 1.1] [--shot 0.9]

words.json   = [[start, end, "slowo"], ...] z tr.py (czasy w nagraniu ZRODLOWYM)
exclude.json = [[start, end, "powod"], ...] fragmenty do wyciecia (zerkniecia w notatki, dygresje,
               zdania spowalniajace, powtorzone/zle duble). Czasy w nagraniu zrodlowym.

Wynik w OUT_DIR:
  main.mov        - pociety film 1080x1920 30 fps z dzwiekiem (to jest "nagranie A"; maska z niego = "nagranie B")
  words2.json     - slowa z czasami PRZELICZONYMI na os czasu gotowej rolki (do napisow)
  cut_plan.json   - lista ujec: zrodlo od-do, wyjscie od-do, zoom, przesuniecie (do kontroli qc.py)
"""
import json, math, subprocess, sys, argparse, os

FPS = 30
GAP_MAX = 0.15          # pauza dluzsza niz to = ciecie
PAD_IN = 0.04           # zapas przed pierwszym slowem (s, zrodlo)
PAD_OUT = 0.10          # zapas po ostatnim slowie ujecia - nigdy nie ucinamy koncowki slowa
TAIL_OUT = 0.30         # koniec rolki: 0.3 s po ostatnim slowie (czas WYJSCIOWY)
ZOOMS = [1.0, 1.2, 1.38, 1.08, 1.28, 1.48]
SHIFT = [0, 50, -60, 0, -45, 70]   # przesuniecie w bok w px (kanwa 1080)
# KOREKTA KOLORU (02.12.2026): Ekspozycja -2, Kontrast +2, Czernie -2 - nic wiecej
COLOR = "eq=brightness=-0.012:contrast=1.02,curves=all='0/0 0.06/0.05 1/1'"

def fl(t): return math.floor(t * FPS) / FPS
def ce(t): return math.ceil(t * FPS) / FPS

def probe(src):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", src]))
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    rot = 0
    for sd in v.get("side_data_list", []) or []:
        if "rotation" in sd: rot = int(sd["rotation"])
    w, h = int(v["width"]), int(v["height"])
    if abs(rot) in (90, 270): w, h = h, w
    return w, h, float(j["format"]["duration"]), v.get("color_transfer", "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("words"); ap.add_argument("out")
    ap.add_argument("--exclude", default=None)
    ap.add_argument("--speed", type=float, default=1.1)
    ap.add_argument("--shot", type=float, default=0.9, help="co ile sekund (wyjscie) zmiana kadru")
    ap.add_argument("--no-zoom", action="store_true", help="bez zoomu w main.mov (styl MAGAZINE - zoom robi compose)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    W, H, DUR, trc = probe(a.src)
    if trc in ("arib-std-b67", "smpte2084"):
        print("UWAGA: nagranie HDR (" + trc + ") - dodaj tone-mapping do bt709 przed cieciem.", file=sys.stderr)

    words = [w for w in json.load(open(a.words)) if w[1] > w[0]]
    excl = json.load(open(a.exclude)) if a.exclude else []
    inside = lambda w: any(w[0] < e[1] and w[1] > e[0] for e in excl)
    words = [w for w in words if not inside(w)]
    if not words: sys.exit("brak slow po wykluczeniach")

    # 1) zlep slowa w frazy: przerwa > GAP_MAX albo granica wykluczenia = ciecie
    phrases = [[words[0][0], words[0][1]]]
    for p, w in zip(words, words[1:]):
        crosses = any(p[1] <= e[0] and w[0] >= e[1] - 1e-6 for e in excl)
        if w[0] - p[1] > GAP_MAX or crosses: phrases.append([w[0], w[1]])
        else: phrases[-1][1] = w[1]

    # 2) granice na siatce klatek, z zapasem, bez nakladania (ciaglosc: zrodlo zawsze do przodu)
    segs = []
    for i, (s, e) in enumerate(phrases):
        s2 = fl(max(0, s - PAD_IN))
        last = i == len(phrases) - 1
        e2 = ce(e + (TAIL_OUT * a.speed if last else PAD_OUT))
        if not last: e2 = max(ce(e), min(e2, fl(phrases[i + 1][0] - PAD_IN)))
        e2 = min(e2, fl(DUR))
        if segs and s2 < segs[-1][1]: s2 = segs[-1][1]      # nigdy nie cofamy nagrania
        if e2 - s2 >= 2 / FPS: segs.append([round(s2, 4), round(e2, 4)])

    # 3) podzial na ujecia ~shot s (wyjscie) -> zmiana zoomu; zoom zmienia sie tez na kazdym cieciu
    step_src = a.shot * a.speed
    shots, zi = [], 0
    for s, e in segs:
        n = max(1, round((e - s) / step_src))
        edges = [s] + [fl(s + (e - s) * k / n) for k in range(1, n)] + [e]
        for k in range(n):
            if edges[k + 1] - edges[k] >= 2 / FPS:
                shots.append({"src": [edges[k], edges[k + 1]], "zoom": 1.0 if a.no_zoom else ZOOMS[zi % 6],
                              "shift": 0 if a.no_zoom else SHIFT[zi % 6]}); zi += 1

    # 4) (low-memory) etap 1: kazde ujecie osobno do pliku, etap 2: concat + predkosc + kolor
    from concurrent.futures import ThreadPoolExecutor
    tmp = os.path.join(a.out, "segs"); os.makedirs(tmp, exist_ok=True)
    sc = max(1080 / W, 1920 / H)
    def one(i):
        s0, e0 = shots[i]["src"]; out = os.path.join(tmp, f"s{i:03d}.mkv")
        if os.path.exists(out): return
        vf = f"scale={math.ceil(W*sc/2)*2}:{math.ceil(H*sc/2)*2}:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p"
        af = f"afade=t=in:d=0.008,afade=t=out:st={max(0,e0-s0-0.008):.3f}:d=0.008,aresample=48000"
        subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss",f"{s0:.4f}","-i",a.src,"-t",f"{e0-s0:.4f}","-vf",vf,"-af",af,
            "-r","30","-c:v","libx264","-preset","ultrafast","-crf","10","-c:a","pcm_s16le",out],check=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(one, range(len(shots))))
    lst = os.path.join(a.out, "segs.txt")
    open(lst, "w").write("".join(f"file 'segs/s{i:03d}.mkv'\n" for i in range(len(shots))))
    vf = f"setpts=PTS/{a.speed},fps={FPS},{COLOR},format=yuv420p"
    af = f"atempo={a.speed},loudnorm=I=-14:TP=-1.0:LRA=9,aresample=48000"
    subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-f","concat","-safe","0","-i",lst,"-vf",vf,"-af",af,
        "-c:v","libx264","-preset","medium","-crf","14","-pix_fmt","yuv420p","-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709",
        "-c:a","aac","-b:a","192k",os.path.join(a.out,"main.mov")],check=True)

    # 5) przelicz slowa na os czasu rolki
    t_out, plan, w2 = 0.0, [], []
    for sh in shots:
        s, e = sh["src"]; d = (e - s) / a.speed
        plan.append({"src": [s, e], "out": [round(t_out, 4), round(t_out + d, 4)], "zoom": sh["zoom"], "shift": sh["shift"]})
        for w in words:
            mid = (w[0] + w[1]) / 2
            if s <= mid < e:
                w2.append([round(t_out + (max(w[0], s) - s) / a.speed, 3), round(t_out + (min(w[1], e) - s) / a.speed, 3), w[2]])
        t_out += d
    json.dump(w2, open(os.path.join(a.out, "words2.json"), "w"), ensure_ascii=False)
    json.dump({"speed": a.speed, "fps": FPS, "duration": round(t_out, 3), "shots": plan,
               "last_word_end": w2[-1][1] if w2 else None}, open(os.path.join(a.out, "cut_plan.json"), "w"), indent=1)
    print(f"OK: {len(shots)} ujec, {t_out:.2f} s, slow {len(w2)}/{len(words)}")

if __name__ == "__main__":
    main()
```

### PLIK: `scripts/patrycja/align_words.py`
```python
import json,re,wave,numpy as np
CH=json.load(open("/tmp/s/chunks_spec.json"))
w=wave.open("/tmp/w/src16k.wav");A=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
HOP=160
env=np.array([np.sqrt(np.mean(A[i:i+320]**2)) for i in range(0,len(A)-320,HOP)])
NUM={"5425":11,"11":5,"304":4,"16":4,"956":9,"1356":8,"3617":10,"5425,92":19,"300":2,"3600":7,"430":6,"65":5,"12%":6,"32%":7,"10%":5,"2026":9,"31":7,"zł":2,"11 304":9,"16 956":13}
def syl(x):
    if x in NUM:return NUM[x]
    if re.search(r"\d",x):return 4
    x=x.lower();x=re.sub(r"i(?=[aeiouyąęó])","",x)
    n=len(re.findall(r"[aeiouyąęó]",x));return max(1,n)
out=[]
for a,b,t in CH:
    toks=re.findall(r"\d+(?: \d{3})+(?:,\d+)?|\S+",t)
    wt=np.array([syl(x)+0.6 for x in toks],float);cum=np.concatenate([[0],np.cumsum(wt)])/wt.sum()
    bounds=[a+(b-a)*c for c in cum]
    for k in range(1,len(toks)):
        t0=bounds[k];lo=int((t0-0.09)*100);hi=int((t0+0.09)*100)+1
        lo=max(lo,int((a+0.05)*100));hi=min(hi,int((b-0.05)*100))
        if hi>lo:
            seg=env[lo:hi];bounds[k]=(lo+int(np.argmin(seg)))/100
    for k,x in enumerate(toks):
        s,e=bounds[k],bounds[k+1]
        if e-s<0.06:e=s+0.06
        out.append([round(s,3),round(e,3),x])
json.dump(out,open("/tmp/s/words_aligned.json","w"),ensure_ascii=False)
print(len(out))
```

### PLIK: `scripts/patrycja/transcribe_sherpa.py`
```python
#!/usr/bin/env python3
"""Kontrolna transkrypcja nagrania (sherpa-onnx whisper-turbo, po polsku) - do SPRAWDZENIA napisow.
Uzycie: python3 transcribe_sherpa.py main.mov
Model: pip install sherpa-onnx; curl -sL -o w.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 && tar xjf w.tar.bz2
(ZMIENNA SHERPA_DIR = katalog modelu, domyslnie ./sherpa-onnx-whisper-turbo). Dziala tez w chmurze (GitHub nie jest blokowany).
Dzieli nagranie na ~8 s kawalki w pauzach (limit tokenow Whisper) i wypisuje tekst kazdego. Porownaj z words2.json:
formy rodzaju (byleś/byłaś), zjedzone lub dodane slowa."""
import sys, os, subprocess, wave, numpy as np, sherpa_onnx
src = sys.argv[1]; d = os.environ.get("SHERPA_DIR", "sherpa-onnx-whisper-turbo") + "/"
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", "/tmp/_a.wav"], check=True)
w = wave.open("/tmp/_a.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768; dur = len(x) / 16000
r = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "turbo-encoder.int8.onnx", decoder=d + "turbo-decoder.int8.onnx",
                                               tokens=d + "turbo-tokens.txt", language="pl", task="transcribe", num_threads=4)
# ciecie w najcichszych miejscach okolo co 8 s
env = np.abs(x); hop = 1600; e = np.array([env[i:i + hop].mean() for i in range(0, len(x) - hop, hop)])
cuts = [0.0]
while dur - cuts[-1] > 10:
    lo = int((cuts[-1] + 6) * 10); hi = int((cuts[-1] + 10) * 10)
    cuts.append((lo + int(np.argmin(e[lo:hi]))) / 10)
cuts.append(dur)
for a, b in zip(cuts, cuts[1:]):
    s = r.create_stream(); s.set_option("max_tokens_per_second", "24")
    s.accept_waveform(16000, x[int(a * 16000):int(b * 16000)]); r.decode_stream(s)
    print(f"{a:5.1f}-{b:5.1f}: {s.result.text}")
```

### PLIK: `scripts/patrycja/overlay_magazine.html`
```html
<!doctype html><html><head><meta charset="utf-8">
<!-- STYL "MAGAZINE" - rolki Patrycji Kuzmiuk.
     Uklady kadru (layouts.py) zmieniaja sie co ~2 s: cover / frame / grid / split.
     LAYER='page' : strona magazynu (statyczna, pod nagraniem)
     LAYER='back' : masthead (naglowek + SloopScript HTML), ramki kafelkow, gradient pod mastheadem
     LAYER='front': napisy, wyroznienia, cytaty (pull quotes), kwoty, naklejki, przypis, CTA
     Fonty: Montserrat + SloopScript (z folderu fonts/ przez @font-face). BRAK plikow sloop_*.png z Canvy.
     Naklejki: pelne obrazki w zaokraglonych kartach 24px, bez wycinania tla (bez rembg). -->
<style>
@font-face {
  font-family: 'SloopScript';
  src: url('../../fonts/SloopScript.ttf') format('truetype'),
       url('/workspaces/OpenMontage/fonts/SloopScript.ttf') format('truetype');
  font-weight: normal;
  font-style: normal;
}
@font-face {
  font-family: 'Bristol';
  src: url('../../fonts/Bristol.otf') format('opentype'),
       url('/workspaces/OpenMontage/fonts/Bristol.otf') format('opentype');
  font-weight: normal;
  font-style: normal;
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;background:transparent;overflow:hidden}
.a{position:absolute}
.hd{font-family:Montserrat, sans-serif;font-weight:800;text-transform:uppercase;white-space:nowrap;letter-spacing:.04em;line-height:1}
.sloop-text{font-family:'SloopScript', cursive, sans-serif;font-weight:normal;text-transform:lowercase;color:#6e0000;white-space:nowrap;display:inline-block;line-height:1;vertical-align:middle}
.cap{font-family:Montserrat, sans-serif;font-weight:700;white-space:nowrap;border-radius:14px;padding:12px 22px 14px;line-height:1.1}
.cta-w{display:inline-flex;align-items:center;gap:14px;background:#6e0000F5;border:3px solid #fffbef;border-radius:18px;padding:16px 28px;box-shadow:0 14px 30px rgba(80,55,40,.25);font-family:Montserrat,sans-serif;font-weight:800;color:#fffbef;letter-spacing:.06em}
</style></head><body><div id="root"></div>
<script>
const C={cream:'#fffbef',capText:'#896a55',head:'#735945',wine:'#6e0000',paper:'#f7f3e8'};
const SAFE={x0:113,x1:972,y0:218,y1:1538,yNotch:1190,xNotch:923};
const PL=window.PLAN,WD=window.WORDS,FRI=window.FR||[],LAYER=window.LAYER,DUR=window.DUR;
const WARN=new Set(),SFX=[],CAPS=[];
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),eo=x=>1-Math.pow(1-cl(x),3);
const inT=(t,o)=>t>=o.t0&&t<o.t1;
const fadeOut=(t,o,d=.1)=>cl((o.t1-t)/d);
const rise=(t,o,d=.25)=>{const k=eo((t-o.t0)/d);return {op:cl((t-o.t0)/d)*fadeOut(t,o),tf:`translateY(${(1-k)*26}px)`}};
const fi=t=>FRI[Math.min(FRI.length-1,Math.max(0,Math.round(t*30)))]||['frame',[340,620,400,480]];
const LAYOUT=t=>fi(t)[0];
const faceU=(a,b)=>{let x=1e9,y=1e9,r=-1e9,bb=-1e9;for(let i=Math.round(a*30);i<=Math.round(b*30);i++){const f=fi(i/30)[1];x=Math.min(x,f[0]);y=Math.min(y,f[1]);r=Math.max(r,f[0]+f[2]);bb=Math.max(bb,f[1]+f[3])}return{x,y,r,b:bb}};
const onFootageTop=l=>l==='cover'||l==='split';      // gorna czesc kadru to nagranie -> jasny tekst
// ===== SLOOP: lokalny font zamiast PNG z Canvy =====
// "sloop" moze byc slowem ("masz") albo stara nazwa pliku ("sloop_masz.png") - zawsze renderujemy tekst.
function sloopWord(o){
  let s=(o.sloop_text||o.sloop||''); if(typeof s!=='string')return '';
  s=s.trim();
  if(/\.(png|jpe?g|webp)$/i.test(s)) s=s.replace(/^.*\//,'').replace(/\.(png|jpe?g|webp)$/i,'').replace(/^sloop[_-]?/i,'');
  return s.toLowerCase();
}
// ===== NAPISY =====
const fixTy=s=>s.replace(/^(ty|tobie|ciebie|cię|twój|twoja|twoje|twojego|twojej|twoim|twoich|twoimi|twoją)([.,?!]*)$/i,(m,w,p)=>w[0].toUpperCase()+w.slice(1).toLowerCase()+p);
const BIGS=()=>(PL.quotes||[]).concat(PL.amounts||[]);
function buildCaps(){
  if((PL.bigwords||[]).length)WARN.add('plan.json ma "bigwords" - duze slowa Impact sa usuniete; uzyj "quotes"');
  if(PL.captions&&PL.captions.length){PL.captions.forEach(c=>CAPS.push(c));return}
  const ws=WD.map(w=>({t0:w[0],t1:w[1],w:fixTy(w[2].trim())})).filter(w=>w.w);
  const norm=s=>s.toLowerCase().replace(/[.,?!„”"]/g,'');
  const bigOf=w=>BIGS().find(b=>(b.words||[]).length&&b.t0<=w.t0+.02&&b.t1>=w.t1-.02&&b.words.map(norm).includes(norm(w.w)));
  let i=0,lastEnd=0;
  while(i<ws.length){const b=bigOf(ws[i]);
    if(b){if(CAPS.length&&b.t0-CAPS[CAPS.length-1].t1<.6)CAPS[CAPS.length-1].t1=b.t0;lastEnd=Math.max(lastEnd,b.t1);i++;continue}
    let ch=[ws[i]];
    if(i+1<ws.length&&!bigOf(ws[i+1])&&(ws[i].w+' '+ws[i+1].w).length<=14&&ws[i+1].t0-ws[i].t1<.12&&!/[.?!,]$/.test(ws[i].w))ch.push(ws[i+1]);
    let t0=ch[0].t0;if(lastEnd>0&&t0-lastEnd<.6&&t0>lastEnd)t0=lastEnd;
    CAPS.push({t0,t1:ch[ch.length-1].t1,text:ch.map(x=>x.w).join(' ')});lastEnd=ch[ch.length-1].t1;i+=ch.length}
  for(let k=0;k<CAPS.length-1;k++){const g=CAPS[k+1].t0-CAPS[k].t1;if(g>0&&g<.6)CAPS[k].t1=CAPS[k+1].t0}
  if(CAPS.length)CAPS[CAPS.length-1].t1=Math.min(DUR,CAPS[CAPS.length-1].t1+.3)}
function clampEl(el,name){const r=el.getBoundingClientRect();
  if(r.width>SAFE.x1-SAFE.x0+2)WARN.add('ZA SZEROKIE (skroc tekst): '+name);
  let dx=0,dy=0;if(r.left<SAFE.x0)dx=SAFE.x0-r.left;else if(r.right>SAFE.x1)dx=SAFE.x1-r.right;
  if(r.top<SAFE.y0)dy=SAFE.y0-r.top;else if(r.bottom>SAFE.y1)dy=SAFE.y1-r.bottom;
  if(r.bottom+dy>SAFE.yNotch&&r.right+dx>SAFE.xNotch)dx=Math.min(dx,SAFE.xNotch-r.right);
  const p=el.closest('.box')||el;
  if(dx||dy){p.style.left=(parseFloat(p.style.left)||0)+dx+'px';p.style.top=(parseFloat(p.style.top)||0)+dy+'px'}}
const TILES={frame:[[90,400,900,1250]],grid:[[60,380,960,840],[60,1240,470,470],[550,1240,470,470]],split:[[0,0,1080,1060]],cover:[]};
// ===== PAGE: papier magazynu =====
function page(){
  const grain=`<svg class="a" width="1080" height="1920" style="left:0;top:0;opacity:.16;mix-blend-mode:multiply"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .36  0 0 0 0 .28  0 0 0 .5 0"/></filter><rect width="1080" height="1920" filter="url(#g)"/></svg>`;
  document.getElementById('root').innerHTML=`<div class="a" style="left:0;top:0;width:1080px;height:1920px;background:${C.paper}"></div>
   <div class="a" style="left:0;top:0;width:1080px;height:1920px;background:linear-gradient(180deg,#fffdf6 0%,${C.paper} 60%,#efe7da 100%)"></div>${grain}`}
// ===== BACK: masthead + ramki =====
function back(t){const L=LAYOUT(t);let h='';
  if(onFootageTop(L))h+=`<div class="a" style="left:0;top:0;width:1080px;height:640px;background:linear-gradient(180deg,rgba(60,42,32,.55),rgba(60,42,32,0))"></div>`;
  if(L==='cover')h+=`<div class="a" style="left:36px;top:36px;width:1008px;height:1848px;border:2px solid ${C.cream}AA"></div>`;
  (TILES[L]||[]).forEach(([x,y,w,hh],k)=>{if(L==='split')return;h+=`<div class="a" style="left:${x}px;top:${y}px;width:${w}px;height:${hh}px;border:${L==='cover'?'2px solid '+C.cream:'7px solid '+C.wine}"></div>`;
    if(L==='grid'&&k>0)h+=`<div class="a" style="left:${x+18}px;top:${y+16}px;font:700 18px Montserrat;letter-spacing:.3em;color:${C.cream};text-shadow:0 1px 6px rgba(0,0,0,.35)">0${k}</div>`});
  if(L==='split')h+=`<div class="a" style="left:90px;top:1090px;width:900px;height:6px;background:${C.wine}"></div>`;
  const band=onFootageTop(L);   // na nagraniu masthead stoi na kremowym pasku (jak na okladce)
  if(band)h+=`<div class="a" style="left:0;top:${SAFE.y0+40}px;width:1080px;height:150px;background:${C.wine}F0;border-top:3px solid ${C.cream};border-bottom:3px solid ${C.cream};box-shadow:0 10px 26px rgba(40,10,10,.35)"></div>`;
  const light=false,col=band?C.cream:C.wine,sh='';
  h+=`<div class="a" style="left:0;width:1080px;top:${SAFE.y0+6}px;text-align:center;font:600 20px Montserrat;letter-spacing:.34em;color:${band?C.cream:C.wine};${band?'text-shadow:0 2px 10px rgba(40,25,18,.5);':''}">${(PL.issue||'EDUKACJA FINANSOWA').toUpperCase()}</div>`;
  if(L==='frame'||L==='split')h+=`<div class="a" style="left:90px;width:900px;top:1676px;display:flex;align-items:center;gap:18px"><div style="flex:1;height:2px;background:${C.wine};opacity:.7"></div><div style="font:600 20px Montserrat;letter-spacing:.32em;color:${C.wine}">${(PL.kicker||'KUŹMIUK FINANSE').toUpperCase()}</div><div style="flex:1;height:2px;background:${C.wine};opacity:.7"></div></div>`;
  const hd=(PL.headers||[]).find(o=>inT(t,o));
  if(hd&&!(PL.cta&&inT(t,PL.cta))){const o=hd,fs=o.size||(L==='cover'?70:60),cps=o.cps||26;
    const typed=o.text.slice(0,Math.max(0,Math.floor((t-o.t0)*cps))),tDone=o.t0+o.text.length/cps,sk=cl((t-tDone)/.3),shh=o.sloop_h||Math.round(fs*1.8);
    const sw=sloopWord(o);
    h+=`<div class="a hdw" style="left:0;width:1080px;top:${o.y||(band?265:262)}px;display:flex;justify-content:center;align-items:center;gap:${o.gap??18}px;opacity:${fadeOut(t,o)}">
      <span class="hd" style="font-size:${fs}px;color:${o.color&&!light?o.color:col};${sh}">${typed}<span style="visibility:hidden">${o.text.slice(typed.length)}</span></span>
      ${sw?`<span class="sloop-text" style="font-size:${shh}px;opacity:${sk};color:${band?C.cream:'#6e0000'};">${sw}</span>`:''}
      ${o.after?`<span class="hd" style="font-size:${fs}px;color:${col};opacity:${sk};${sh}">${o.after}</span>`:''}</div>`}
  document.getElementById('root').innerHTML=h;
  document.querySelectorAll('.hdw').forEach(e=>{const k=[...e.children];const Lx=Math.min(...k.map(c=>c.getBoundingClientRect().left)),R=Math.max(...k.map(c=>c.getBoundingClientRect().right));
    if(R-Lx>SAFE.x1-SAFE.x0)WARN.add('NAGLOWEK ZA DLUGI (skroc, nie zmniejszaj Sloop): '+e.textContent.trim().slice(0,40))})}
// ===== 5 ANIMOWANYCH CTA (kolory marki Patrycji) =====
function ctaWidget(t,o){
  const type=String(o.type||'').toLowerCase().replace(/[\s-]+/g,'_');
  if(!type)return '';
  const p=cl((t-o.t0)/Math.max(.3,(o.anim||.55)));           // 0..1 wejscie
  const scale=.86+.14*eo(p);
  const wrap=`transform:scale(${scale});opacity:${cl(p*1.6)}`;
  const A=C.cream, K=C.wine;
  if(type==='obserwuj'||type==='follow'){
    const done=p>.62;
    const ig=`<svg width="30" height="30" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5.5" fill="none" stroke="${A}" stroke-width="2.2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="${A}" stroke-width="2.2"/><circle cx="17.2" cy="6.8" r="1.3" fill="${A}"/></svg>`;
    return `<div class="cta-w" style="${wrap}">${ig}${done?'OBSERWUJESZ <span style="font-size:1.15em">✓</span>':'OBSERWUJ'}</div>`;
  }
  if(type==='komentarz'||type==='comment'){
    const kw=String(o.keyword||o.text||'SŁOWO').toUpperCase();
    const n=Math.floor(cl((t-o.t0-.18)/.7)*kw.length);
    return `<div class="cta-w" style="${wrap};border-radius:26px 26px 26px 6px"><svg width="34" height="34" viewBox="0 0 24 24"><path d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4V5a2 2 0 0 1 2-2z" fill="none" stroke="${A}" stroke-width="2.2"/></svg> <span>${kw.slice(0,n)}<span style="visibility:hidden">${kw.slice(n)}</span></span></div>`;
  }
  if(type==='wyslij'||type==='send'){
    const fly=cl((t-o.t0-.35)/.55);
    return `<div class="cta-w" style="${wrap}"><svg width="38" height="38" viewBox="0 0 24 24" style="transform:translate(${fly*12}px,${-fly*8}px) rotate(${-fly*14}deg)"><path d="M3 11l18-8-8 18-2-7-8-3z" fill="${A}"/></svg> WYŚLIJ</div>`;
  }
  if(type==='link_w_bio'||type==='link'||type==='bio'){
    const slide=cl((t-o.t0)/.7);
    return `<div class="cta-w" style="${wrap};min-width:430px;justify-content:space-between">LINK W BIO <span style="display:inline-block;transform:translateX(${slide*16}px);font-size:1.2em">→</span></div>`;
  }
  if(type==='zapisz'||type==='save'){
    const fill=cl((t-o.t0)/.85);
    return `<div class="cta-w" style="${wrap}"><svg width="30" height="36" viewBox="0 0 24 28"><rect x="3" y="2" width="18" height="24" rx="3" fill="none" stroke="${A}" stroke-width="2.4"/><rect x="5.2" y="${26-21*fill}" width="13.6" height="${21*fill}" rx="1.5" fill="${A}"/></svg> ZAPISZ</div>`;
  }
  return '';
}
// ===== FRONT =====
function front(t){const L=LAYOUT(t);let h='';const busy=BIGS().some(o=>inT(t,o)&&o.hide_caption!==false);
  if(PL.cta&&inT(t,PL.cta)){const o=PL.cta,typed=o.text.slice(0,Math.max(0,Math.floor((t-o.t0)*(o.cps||14))));
    h+=`<div class="a box" style="left:0;width:1080px;text-align:center;top:${o.y||(onFootageTop(L)?272:262)}px"><span class="hd fx" data-n="CTA" style="display:inline-block;font-size:${o.size||88}px;color:${onFootageTop(L)?C.cream:C.wine};letter-spacing:.08em">${typed}<span style="visibility:hidden">${o.text.slice(typed.length)}</span></span></div>`;
    const wg=ctaWidget(t,o);
    if(wg && !o.hide_widget)h+=`<div class="a box" style="left:0;width:1080px;text-align:center;top:${o.widget_y||((o.y||(onFootageTop(L)?272:262))+(o.size||88)+26)}px"><div class="fx" data-n="CTA-widget" style="display:inline-block;transform:scale(${o.widget_scale||1});transform-origin:top center">${wg}</div></div>`}
  const hl0=(PL.highlights||[]).find(o=>inT(t,o)),cap=hl0||(!busy&&CAPS.find(o=>inT(t,o)));
  const nrm=x=>x.toLowerCase().replace(/[.,?!„”"]/g,''),hl=hl0||(cap&&(PL.strong_words||[]).some(w=>nrm(cap.text).split(' ').includes(w))?cap:null);
  if(cap){const f=faceU(cap.t0,cap.t1);
    const y=L==='split'?1130:L==='grid'?Math.min(1460,Math.max(1120,f.b+24)):Math.min(1460,Math.max(PL.caption_y||1390,f.b+30));
    h+=`<div class="a box" style="left:0;width:1080px;text-align:center;top:${y}px"><span class="cap fx" data-n="napis" style="font-size:${PL.caption_size||44}px;display:inline-block;background:${(hl||/\d/.test(cap.text))?C.wine:C.cream};color:${(hl||/\d/.test(cap.text))?C.cream:C.capText};box-shadow:0 6px 18px rgba(80,55,40,.2)">${cap.text}</span></div>`}
  (PL.quotes||[]).forEach(o=>{if(!inT(t,o))return;const {op,tf}=rise(t,o);
    if(L==='split'){ // wielki cytat na stronie pod nagraniem
      h+=`<div class="a box" style="left:110px;top:${o.y||1125}px;width:860px;opacity:${op};transform:${tf}"><div class="fx" data-n="cytat" style="background:${C.wine}F5;padding:34px 44px 40px;border:3px solid ${C.cream};outline:3px solid ${C.wine}">
        <div style="font:800 150px/.62 Montserrat;color:${C.cream};height:70px">“</div>
        <div style="font:800 ${o.size||62}px/1.05 Montserrat;color:${C.cream};text-transform:uppercase">${o.text}</div>
        </div></div>`}
    else{const side=o.side||'left',w=o.w||600,f=faceU(o.t0,o.t1),x=side==='right'?1080-60-w:side==='center'?(1080-w)/2:60,y=o.y||Math.min(1180,Math.max(f.b+20,900));
      h+=`<div class="a box" style="left:${x}px;top:${y}px;width:${w}px;opacity:${op};transform:${tf}"><div class="fx" data-n="cytat" style="background:${C.wine}F5;padding:24px 32px 28px;border:3px solid ${C.cream};outline:3px solid ${C.wine};box-shadow:0 18px 40px rgba(80,55,40,.25)">
        <div style="font:800 96px/.6 Montserrat;color:${C.cream};height:44px">“</div><div style="font:800 ${o.size||48}px/1.08 Montserrat;color:${C.cream};text-transform:uppercase">${o.text}</div></div></div>`}});
  (PL.amounts||[]).forEach(o=>{if(!inT(t,o))return;const {op,tf}=rise(t,o,.22);
    const fa=faceU(o.t0,o.t1),y=o.y||(L==='split'?1160:Math.min(1300,Math.max(fa.b+30,900)));
    h+=`<div class="a box" style="left:0;width:1080px;top:${y}px;text-align:center;opacity:${op};transform:${tf}"><div class="fx" data-n="kwota ${o.text}" style="display:inline-block;background:${C.wine}F5;padding:22px 44px 26px;border:3px solid ${C.cream};outline:3px solid ${C.wine};box-shadow:0 18px 40px rgba(80,55,40,.25)">
      ${o.label?`<div style="font:600 22px Montserrat;letter-spacing:.3em;color:${C.cream}CC;margin-bottom:8px">${o.label.toUpperCase()}</div>`:''}
      <div style="font:800 ${o.size||112}px/1 Montserrat;color:${C.cream};white-space:nowrap">${o.text}</div></div></div>`;
    if(PL.footnote&&/\*/.test(o.text))h+=`<div class="a" style="left:0;width:1080px;text-align:center;top:1500px;font:600 22px Montserrat;color:${L==='frame'?C.head:C.cream};text-shadow:${L==='frame'?'none':'0 1px 8px rgba(0,0,0,.5)'}">${PL.footnote}</div>`});
  // NAKLEJKI: pelne obrazki, zaokraglone rogi 24px, cien, kremowa ramka - BEZ wycinania tla
  (PL.stickers||[]).forEach((o,i)=>{if(!inT(t,o))return;const k=eo((t-o.t0)/.25),rot=o.rot??(i%2?5:-4);
    const inner=o.emoji?`<div style="font-size:${o.w||180}px;line-height:1">${o.emoji}</div>`:`<img src="${o.file}" style="width:${o.w||280}px;display:block;border-radius:24px;box-shadow:0 10px 20px rgba(80,55,40,0.25);border:3px solid #fffbef;">`;
    h+=`<div class="a box" style="left:${o.x}px;top:${o.y}px;opacity:${cl((t-o.t0)/.15)*fadeOut(t,o)};transform:rotate(${rot}deg) scale(${.8+.2*k})"><div class="fx" data-n="naklejka ${i+1}">${inner}</div></div>`});
  // STALA NAKLEJKA KONTA IG w ostatnich 1.3 s (bezpieczna strefa, nigdy na twarzy)
  if (DUR && t >= DUR - 1.3 && !PL.no_insta_sticker) {
    const t0 = DUR - 1.3, k = eo((t - t0) / 0.25);
    const instaImg = PL.insta_sticker || 'assets/insta_patrycja.png';
    const iw = PL.insta_sticker_w || 300, ix = PL.insta_sticker_x ?? Math.round((1080 - iw) / 2), iy = PL.insta_sticker_y ?? 1090;
    const inner = `<img src="${instaImg}" style="width:${iw}px;display:block;border-radius:24px;box-shadow:0 10px 20px rgba(80,55,40,0.25);border:3px solid #fffbef;">`;
    h += `<div class="a box" style="left:${ix}px;top:${iy}px;opacity:${cl((t - t0) / 0.15)};transform:scale(${0.8 + 0.2 * k})"><div class="fx" data-n="insta_sticker">${inner}</div></div>`;
  }
  document.getElementById('root').innerHTML=h;
  document.querySelectorAll('.fx').forEach(e=>clampEl(e,e.dataset.n));
  const f=fi(t)[1];document.querySelectorAll('.fx').forEach(e=>{if(e.dataset.n==='CTA'||e.dataset.n==='CTA-widget'||e.dataset.n==='insta_sticker')return;const r=e.getBoundingClientRect();
    const ov=Math.max(0,Math.min(r.right,f[0]+f[2])-Math.max(r.left,f[0]))*Math.max(0,Math.min(r.bottom,f[1]+f[3]*.85)-Math.max(r.top,f[1]+f[3]*.1));
    if(ov>f[2]*f[3]*.08)WARN.add('ZASLANIA TWARZ @'+t.toFixed(2)+'s: '+e.dataset.n)})}
function buildSfx(){
  (PL.headers||[]).forEach(o=>{const n=o.text.length,c=o.cps||26;for(let i=0;i<n;i+=2)SFX.push([o.t0+i/c,'key',.18])});
  if(PL.cta){const o=PL.cta,n=o.text.length,c=o.cps||14;for(let i=0;i<n;i++)SFX.push([o.t0+i/c,'key',.18]);
    const type=String(o.type||'').toLowerCase();const mid=o.t0+Math.min(.7,(o.t1-o.t0)*.5);
    if(type.includes('obserw')||type.includes('follow'))SFX.push([mid,'follow',.22]);
    else if(type.includes('wyslij')||type.includes('send')||type.includes('link')||type.includes('bio'))SFX.push([o.t0,'whoosh',.18]);
    else if(type.includes('koment')||type.includes('comment')||type.includes('zapis')||type.includes('save'))SFX.push([mid,'pop',.2]);
  }
  (PL.quotes||[]).forEach(o=>SFX.push([o.t0,'pop',.25]));
  (PL.amounts||[]).forEach(o=>SFX.push([o.t0,'cash',.09]));
  (PL.stickers||[]).forEach(o=>SFX.push([o.t0,'pop',.15]));
  if (DUR && DUR > 1.3) SFX.push([DUR - 1.3, 'follow', 0.25]);
  (PL.extra_sfx||[]).forEach(e=>SFX.push(e));
  const ded=[];SFX.sort((a,b)=>a[0]-b[0]).forEach(e=>{const p=ded[ded.length-1];
    if(p&&p[1]===e[1]&&Math.abs(p[0]-e[0])<.12){if(e[2]>p[2])p[2]=e[2]}else ded.push(e.slice())});
  SFX.length=0;ded.forEach(e=>SFX.push(e))}
buildCaps();buildSfx();
window.render=t=>{LAYER==='page'?page():LAYER==='back'?back(t):front(t)};
window.REPORT=()=>({captions:CAPS,sfx:SFX,warnings:[...WARN]});
</script></body></html>
```

### PLIK: `scripts/patrycja/render_patrycja.py`
```python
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
            pg.evaluate(f"render({fr/30})"); pg.screenshot(path=fn, omit_background=True)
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
```

### PLIK: `scripts/patrycja/sfx_patrycja.py`
```python
#!/usr/bin/env python3
"""
sfx_patrycja.py - efekty dzwiekowe Patrycji i Any (BEZ muzyki w tle).
usage: python sfx_patrycja.py sfx.json out.wav total_sec
sfx.json: [[t, rodzaj, glosnosc], ...]
rodzaje: key (klawiatura), pop, cash (kasa), ding, whoosh, swish, follow (chime subskrypcji IG)
glosnosc jak w CapCut: 0.21 = 21%. Jezeli w folderze sfx/ leza pliki <rodzaj>.wav
(np. z biblioteki CapCut / elementow do montazu) - zostana uzyte zamiast syntetycznych.
"""
import json, sys, wave, os
import numpy as np
SR = 48000; rng = np.random.default_rng(7)
def env(n, a=.002, d=.05):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same") if k > 1 else x
def key():   # suchy klik klawisza maszyny
    n = int(SR * .06); t = np.arange(n) / SR
    return (lp(rng.standard_normal(n), 2) * .6 + np.sin(2*np.pi*2400*t) * .25) * env(n, .0004, .012)
def pop():   # miekki "blob" pop
    n = int(SR * .12); t = np.arange(n) / SR; f = 900 - 600 * t / t[-1]
    return np.sin(2*np.pi*np.cumsum(f)/SR) * env(n, .002, .035)
def cash():  # cicha kasa: dzwonek + brzek
    n = int(SR * .5); t = np.arange(n) / SR
    return (np.sin(2*np.pi*2093*t) + .5*np.sin(2*np.pi*3136*t)) * env(n, .002, .15) * .6 + lp(rng.standard_normal(n), 3) * env(n, .001, .02) * .3
def ding():
    n = int(SR * .7); t = np.arange(n) / SR
    return (np.sin(2*np.pi*1568*t) + .4*np.sin(2*np.pi*3136*t)) * env(n, .003, .25)
def whoosh():  # miekkie "swhoosh" - szum z przesuwajacym sie pasmem (jak "air" w sfx2.py)
    n = int(SR * .45); t = np.arange(n) / SR
    f = 280 + 1700 * (t / t[-1])                      # pasmo wedrujace w gore
    x = rng.standard_normal(n) * (0.55 + 0.45 * np.sin(2*np.pi*np.cumsum(f)/SR))
    e = np.minimum(1, t / .06) * np.exp(-np.maximum(0, t - .10) / .13)
    return lp(x, 9) * e
def swish():  # krotszy, wyzszy "swish"
    n = int(SR * .26); t = np.arange(n) / SR
    f = 700 + 2600 * (t / t[-1])
    x = rng.standard_normal(n) * (0.6 + 0.4 * np.sin(2*np.pi*np.cumsum(f)/SR))
    return lp(x, 5) * env(n, .004, .06)
def _tone(f, dur, d, amp=1.0):
    n = int(SR * dur); t = np.arange(n) / SR
    return amp * np.sin(2*np.pi*f*t) * np.exp(-t / d)
def follow():  # czysty, miekki dwutonowy chime/klik subskrypcji IG
    out = np.zeros(int(SR * .6))
    a = _tone(880.0, .30, .09, .55); b = _tone(1318.5, .42, .12, .65)
    out[:len(a)] += a
    i = int(SR * .09); out[i:i + len(b)] += b[:len(out) - i]
    return out
GEN = {"key": key, "pop": pop, "cash": cash, "ding": ding, "type": key, "tap": key, "click": pop,
       "whoosh": whoosh, "swish": swish, "air": whoosh, "follow": follow}
def load(kind):
    p = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "sfx", kind + ".wav")
    if not os.path.exists(p): return None
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    if w.getframerate() != SR: x = np.interp(np.arange(0, len(x), w.getframerate() / SR), np.arange(len(x)), x)
    return x
ev = json.load(open(sys.argv[1])); total = float(sys.argv[3]); n = int(SR * total); out = np.zeros(n)
cache = {}
for t, k, v in ev:
    if k not in cache:
        s = load(k); s = s if s is not None else GEN.get(k, pop)()
        cache[k] = s / (np.abs(s).max() or 1)          # kazdy dzwiek znormalizowany do 1
    s = cache[k] * v * 0.6                             # 0.21 -> szczyt ok. -18 dBFS: slyszalne, ciszej niz glos
    i = int(t * SR)
    if i >= n: continue
    e = min(n, i + len(s)); out[i:e] += s[:e - i]
pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
w = wave.open(sys.argv[2], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print("ok", len(ev))
```

### PLIK: `scripts/patrycja/compose_patrycja.py`
```python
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
```

### PLIK: `scripts/patrycja/qc.py`
```python
#!/usr/bin/env python3
"""
qc.py - KROK 7: kontrola liczbowa gotowej rolki + arkusz kontrolny dla Any.

usage: python qc.py OUT.mp4 cut_plan.json words2.json [plan.json]
Wynik: raport PASS/FAIL na stdout (wklej go Anie) + qc_sheet.jpg (16 klatek z calej rolki).
Rolki z jakimkolwiek FAIL nie oddajesz - poprawiasz i puszczasz qc.py jeszcze raz.
"""
import json, subprocess, sys, re, os
from urllib.parse import unquote

out, planf, wordsf = sys.argv[1], sys.argv[2], sys.argv[3]
ovl = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
P = json.load(open(planf)); W = json.load(open(wordsf))
res = []
def chk(name, ok, info=""): res.append(("PASS" if ok else "FAIL", name, info))

def is_file_ref(s):
    return isinstance(s, str) and (s.startswith("file://") or re.search(r"\.(png|jpe?g|webp)$", s, re.I))

j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", out]))
v = next(s for s in j["streams"] if s["codec_type"] == "video")
a = [s for s in j["streams"] if s["codec_type"] == "audio"]
dur = float(j["format"]["duration"])
chk("1080x1920", (v["width"], v["height"]) == (1080, 1920), f'{v["width"]}x{v["height"]}')
chk("30 fps", v["r_frame_rate"] in ("30/1", "30000/1000"), v["r_frame_rate"])
chk("H.264 + yuv420p", v["codec_name"] == "h264" and v.get("pix_fmt") == "yuv420p", f'{v["codec_name"]} {v.get("pix_fmt")}')
chk("jest dzwiek (AAC)", bool(a) and a[0]["codec_name"] == "aac")
chk("predkosc 1.1x", abs(P["speed"] - 1.1) < 1e-6, str(P["speed"]))

# ciaglosc: zrodlo zawsze do przodu, zero cofniec/powtorek
sh = P["shots"]; back = [(i, sh[i-1]["src"][1], sh[i]["src"][0]) for i in range(1, len(sh)) if sh[i]["src"][0] < sh[i-1]["src"][1] - 1e-4]
chk("brak cofniec nagrania po cieciu", not back, str(back[:3]))
lens = [s["out"][1] - s["out"][0] for s in sh]
chk("zmiana kadru srednio <= 1.0 s", sum(lens) / len(lens) <= 1.0, f"srednio {sum(lens)/len(lens):.2f} s, max {max(lens):.2f} s")
zs = [s["zoom"] for s in sh]; same = sum(1 for i in range(1, len(zs)) if zs[i] == zs[i-1])
if len(set(zs)) > 1: chk("sasiednie ujecia maja rozny zoom", same == 0, f"{same} powtorzen")
lj = os.path.join(os.path.dirname(os.path.abspath(planf)), "layouts.json")
if os.path.exists(lj):
    bl = json.load(open(lj)); lens_l = [b["t1"] - b["t0"] for b in bl]
    chk("uklad kadru zmienia sie (min. 3 zmiany, srednio <= 3.5 s)", len(bl) >= min(4, 1 + int(dur // 2.5)) and sum(lens_l)/len(lens_l) <= 3.5,
        f"{len(bl)} ukladow: " + ", ".join(b["layout"] for b in bl))

# koniec 0.3 s po ostatnim slowie
tail = dur - W[-1][1]
chk("koniec ~0.3 s po ostatnim slowie", 0.25 <= tail <= 0.40, f"{tail:.2f} s")

# pauzy > 0.15 s w glosie (bez koncowki)
if a:
    log = subprocess.run(["ffmpeg", "-nostdin", "-i", out, "-af", "silencedetect=noise=-38dB:d=0.15", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    gaps = [(s, e) for s, e in zip(st, en + [dur]) if s > 0.05 and s < W[-1][1] - 0.02]
    chk("brak pauz > 0.15 s", not gaps, str([(round(s, 2), round(e, 2)) for s, e in gaps[:5]]))
    ln = subprocess.run(["ffmpeg", "-nostdin", "-i", out, "-af", "loudnorm=I=-14:TP=-1:print_format=json", "-f", "null", "-"],
                        capture_output=True, text=True).stderr
    m = re.search(r'"input_i" : "(-?[\d.]+)"', ln); tp = re.search(r'"input_tp" : "(-?[\d.]+)"', ln)
    if m: chk("glosnosc -14 LUFS (+-1.5)", abs(float(m.group(1)) + 14) <= 1.5, f"{m.group(1)} LUFS, TP {tp.group(1) if tp else '?'}")

# napisy: kazde slowo pokryte
if ovl.get("captions"):
    cov = lambda w: any(c["t0"] <= (w[0]+w[1])/2 <= c["t1"] for c in ovl["captions"]) or \
                    any(b["t0"] <= (w[0]+w[1])/2 <= b["t1"] for b in ovl.get("quotes", []) + ovl.get("amounts", []))
    miss = [w[2] for w in W if not cov(w)]
    chk("kazde slowo ma napis", not miss, ", ".join(miss[:10]))
    caps = sorted(ovl["captions"], key=lambda c: c["t0"])
    big = sorted([[b["t0"], b["t1"]] for b in ovl.get("quotes", []) + ovl.get("amounts", [])])
    merged = []
    for b in big:                                   # sasiadujace cytaty/kwoty (przerwa < 0.25 s) = jeden blok
        if merged and b[0] - merged[-1][1] < 0.25: merged[-1][1] = max(merged[-1][1], b[1])
        else: merged.append(list(b))
    holes = [(round(x["t1"], 2), round(y["t0"], 2)) for x, y in zip(caps, caps[1:])
             if y["t0"] - x["t1"] > 0.05 and not any(b[0] <= x["t1"] + 0.03 and b[1] >= y["t0"] - 0.03 for b in merged)]
    chk("napisy bez przerw (luka <= 0.05 s)", not holes, str(holes[:5]))
if ovl:
    n_hl = len(ovl.get("highlights", [])) + len(ovl.get("quotes", []))
    chk("wyroznienia + cytaty oszczednie (<= 4)", n_hl <= 4, str(n_hl))
    chk("brak duzych slow Impact", not ovl.get("bigwords"), "usun bigwords z plan.json")
    n_st = len(ovl.get("stickers", []))
    chk("naklejki 4-6", 4 <= n_st <= 6, str(n_st))
    txt = json.dumps(ovl, ensure_ascii=False)
    chk("brak dlugich myslnikow", "–" not in txt and "—" not in txt)
    bad = re.findall(r"\b(ty|twoj\w*|ci)\b", " ".join(c["text"] for c in ovl.get("captions", [])))
    chk("Ty/Twoje/Ci wielka litera", not bad, ", ".join(bad[:5]))
    for h in ovl.get("headers", []):
        # sloop to teraz slowo renderowane fontem SloopScript; sprawdzamy plik tylko dla starych referencji
        if is_file_ref(h.get("sloop")) and not os.path.exists(unquote(h["sloop"].replace("file://", ""))):
            chk("plik Sloop istnieje", False, h["sloop"])
    for s in ovl.get("stickers", []):
        if is_file_ref(s.get("file")) and not os.path.exists(unquote(s["file"].replace("file://", ""))):
            chk("plik naklejki istnieje", False, s["file"])
    if ovl.get("insta_sticker") and is_file_ref(ovl["insta_sticker"]) and not os.path.exists(unquote(ovl["insta_sticker"].replace("file://", ""))):
        chk("plik naklejki IG istnieje", False, ovl["insta_sticker"])

# arkusz kontrolny: 16 klatek
n = 16; ts = [dur * (i + .5) / n for i in range(n)]
sel = "+".join(f"eq(n\\,{int(t*30)})" for t in ts)
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", out, "-vf",
                f"select='{sel}',scale=270:480,tile=8x2", "-frames:v", "1", "-q:v", "3",
                os.path.join(os.path.dirname(os.path.abspath(out)), "qc_sheet.jpg")])

bad = [r for r in res if r[0] == "FAIL"]
for r in res: print(f"[{r[0]}] {r[1]}  {r[2]}")
print("\nWYNIK:", "WSZYSTKO OK" if not bad else f"{len(bad)} BLEDOW - popraw przed oddaniem")
sys.exit(1 if bad else 0)
```
