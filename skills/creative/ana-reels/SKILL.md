# MONTAŻ ROLEK — FINANSOWY WIECZOREK (Ana Wieczorek)
Guideline + prompt dla OpenMontage. Jeden plik. Agent czyta go w całości przed pierwszym cięciem.
Wersja zaktualizowana: lokalny font Bristol z `fonts/`, dynamiczne intro Richual bez `richual.png`, wyjście do `projects/<id>/renders/`, naklejki jako pełne karty, 5 animowanych CTA, naklejka IG + `follow`, automatyzacja z nagrania, sprzątanie po akceptacji.

---

## CZĘŚĆ 0 — JAK TEGO UŻYĆ (dla Any)

1. Ten plik to skill: `skills/creative/ana-reels/SKILL.md`.
2. Przygotuj folder projektu OpenMontage: `projects/<project-id>/` (kebab-case z tematu), a w nim folder roboczy `work/`:
   - `raw.mov` — surowe nagranie (pion, mówisz do kamery),
   - `stickers/` — naklejki/zdjęcia do tej rolki, nazwane słowem, przy którym mają się pojawić (np. `polisa.png`, `lekarz.jpg`),
   - opcjonalnie `lista.txt` — punkty listy, jeśli w rolce wymieniasz kilka rzeczy.
3. Font **Bristol** jest w repo: `fonts/Bristol.otf` (podpinany przez `@font-face`). Drugi font to **Montserrat**.
4. Cykl **Richual**: nie potrzebujesz już statycznego `richual.png`. Gdy w poleceniu podasz numer odcinka (np. `Richual: #04`), intro generuje `scripts/ana/render_richual_intro.py` z szklanej karty `labelPlate` (`.claude/skills/skill1/components.js`) i synchronizuje je z `assets/richual_intro.wav` (lub `.mp3`/`.mov`).
5. Skopiuj PROMPT z części 1, uzupełnij pola w [nawiasach] i wklej agentowi. Możesz też podać samo `/ana film.mov` — wtedy działa pełna automatyzacja (część 11).

---

## CZĘŚĆ 1 — PROMPT (kopiuj i wklej)

```
Przeczytaj w całości plik skills/creative/ana-reels/SKILL.md (MONTAŻ ROLEK — FINANSOWY WIECZOREK) i stosuj go jako nadrzędne zasady. Gdy coś w domyślnych ustawieniach OpenMontage jest z nim sprzeczne, wygrywa ten plik.

Zadanie: zmontuj rolkę MÓWIONĄ na Instagram Reels z mojego nagrania.
Pipeline: Talking Head. Profil wyjścia: Instagram Reels 1080x1920, 30 fps.
Materiały: [ścieżka do folderu projektu]
Nagłówek na całą rolkę (Bristol, WIELKIE LITERY): [TEKST NAGŁÓWKA]
Kluczowe zdanie, które ma najmocniej przyciągnąć uwagę: [zdanie]
Orzech (zdanie po hooku, „po co to oglądać”): [zdanie / puste — wtedy zaproponuj 3 do wyboru]
Cykl Richual: [tak / nie — numer odcinka, np. Richual: #04]
Nagranie ekranu narzędzia z mojej strony: [nie / tak — plik w folderze projektu]
Lista na ekranie: [nie / tak — punkty w lista.txt]

Ograniczenia:
- Tylko moje nagranie i moje naklejki z folderu stickers/ oraz skatalogowane bazy assets/stickers_ana/. Zero generowania obrazów, wideo, głosu ani muzyki. Budżet: 0 zł.
- Bez korekcji kolorów i bez filtrów. Bez muzyki.
- Nie zmieniaj barwy ani wysokości mojego głosu.

Tryb pracy: zbierz wszystkie decyzje (transkrypcja po cięciach, nagłówek, plan naklejek z czasami, plan zoomów) w JEDNYM podsumowaniu do akceptu, potem renderuj bez kolejnych pytań. Przed oddaniem przejdź całą listę kontrolną z części 9 i wypisz wynik każdego punktu. Gotowy plik zapisz w projects/<id>/renders/ jako ROLKA_[nazwa]_v1.mp4 (NIE w ~/Downloads).
```

---

## CZĘŚĆ 2 — KONTEKST MARKI (krótko)

- Marka: FINANSOWY WIECZOREK, Ana — doradczyni finansowa, ton spokojny, konkretny, ciepły, „quiet luxury”.
- Odbiorczyni: młode dorosłe kobiety. Rolka ma wyglądać jak premium lifestyle, nie jak reklama ubezpieczeń.
- Paleta: #1A0F00, #432911, #F3F2EF, #ECE7D7, akcent pastelowy żółty **#FFF0A4** (jedyny kolor akcentu). Mięta #C1D6CD tylko w tabelach/ramkach, gdy Ana o nią poprosi.
- Fonty: tylko dwa. **Bristol** (`fonts/Bristol.otf`, wyróżniki i nagłówek, zawsze WIELKIE LITERY) i **Montserrat** (cała reszta). Żadnych innych.

---

## CZĘŚĆ 3 — BEZPIECZNA STREFA (twarda reguła)

Na kanwie 1080×1920 każdy napis, nagłówek, naklejka, ramka, lista i przypis mieści się w polu:
- **x 113–972, y 218–1538**,
- poniżej **y 1190** prawa krawędź to **x 923** (prawy dół zajmują przyciski Instagrama),
- najszerszy tekst ≤ 850 px.

Po renderze sprawdź co najmniej 5 klatek z narysowaną ramką tej strefy. Element poza strefą = błąd do poprawy przed oddaniem.

---

## CZĘŚĆ 4 — CIĘCIA I TEMPO (najczęściej poprawiane)

1. **Zero ciszy.** Wycinaj pauzy między zdaniami ORAZ między słowami. Między cięciami nie zostaje żaden moment, w którym Ana nic nie mówi. Cel: ciągły potok mowy.
2. **Tnij w ciszy, nie w słowie.** Granice cięć ustawiaj na podstawie znaczników słów (word-level, np. `faster-whisper`), z marginesem ok. 40–60 ms przed pierwszą i po ostatniej głosce. Nie ucinaj końcówek wyrazów.
3. **Powtórki i poprawki:** jeśli Ana mówi coś kilka razy albo się poprawia, zostaje JEDNA, najlepsza wersja. Wycinaj też zdania, które powtarzają tę samą myśl innymi słowami.
4. **Jeden przekaz na rolkę.** Dygresje wycinasz.
5. **Nigdy nie wycinaj słów niosących sens** (podmiot, kwota, termin, kontekst). Każde zachowane zdanie musi mieć sens samo w sobie.
6. **Wytnij momenty, gdy Ana patrzy poza kamerę** (np. po zakończeniu zdania).
7. **Prędkość:** cała rolka **1.1×** — obraz `setpts=PTS/1.1`, dźwięk `atempo=1.1`. Bez innych zmian tempa i wysokości dźwięku.
8. **Kadr co 1–2 s:** naprzemiennie normalny i lekki zoom ok. 1.1× (na twarz). Przejścia typu punch-in maks. 3–4 na rolkę.
   - **Dynamika od pierwszej sekundy (hook):** zoomy i śledzenie głowy od samego początku (środek zoomu na twarzy z `faces.json` z `prep_linux.py faces`, ruch płynny, nie skokowy).
   - **Zmienny kierunek ruchu kamery:** naprzemiennie push-in i push-out, różne poziomy zoomu (np. 1.0 / 1.08 / 1.15 / 1.2). Nigdy ruch zawsze w jedną stronę.
9. **Koniec:** +1 s obrazu po ostatnim zdaniu.

### Synchronizacja ust (krytyczne)
- Każdy fragment tnij z obrazu i dźwięku z tych samych znaczników czasu, z dokładnością do klatki (re-encode, nie kopiowanie strumienia).
- Po złożeniu: długość ścieżki audio = długość wideo (różnica < 1 klatka). Sprawdź w 3 miejscach (początek, środek, koniec), czy ruch ust zgadza się z głosem.

---

## CZĘŚĆ 5 — DŹWIĘK

### Głos (Ana nagrywa bez mikrofonowej gąbki, kamera nagrywa cicho)
Celem jest naturalny, czysty głos. Wcześniej głos brzmiał źle, bo był mocno podbity, ciężko skompresowany i obcięty filtrem dolnoprzepustowym. Tego nie powtarzaj.
- highpass ok. 90 Hz (usuwa dmuchnięcia i dudnienie),
- łagodne odszumianie (np. `afftdn` z małą siłą),
- EQ: +2–3 dB w okolicy 3 kHz (zrozumiałość),
- kompresor łagodny: ratio ok. 2.5:1, bez „pompowania”,
- loudnorm: I = −14 LUFS, TP = −1.5 dB,
- **bez lowpass, bez zmiany wysokości, bez mocnego gate'a.**
- Po obróbce odsłuchaj fragmenty z trudnymi słowami (np. „Richual” musi brzmieć jak w oryginale, nie jak „Ritual”). Jeśli brzmi inaczej niż surowe nagranie, złagodź obróbkę.

### Efekty dźwiękowe (obowiązkowe)
- **Każdy element, który pojawia się na ekranie** (naklejka, nagłówek, ramka, punkt listy, CTA) ma **wyraźnie słyszalny** efekt: miękki pop, whoosh albo swish.
- Efekty ciszej niż głos (ok. −12 do −16 dB względem głosu), ale słyszalne na telefonie.
- Efekty z biblioteki dźwięków OpenMontage lub wygenerowane syntetycznie (`scripts/patrycja/sfx_patrycja.py` — obsługuje też `whoosh`, `swish`, `follow`); bez muzyki w tle. Muzykę Ana dodaje na Instagramie.
- `sfx_patrycja.py` jest podpięty również pod `/ana` (ten sam generator).

---

## CZĘŚĆ 6 — NAPISY

### Nagłówek (jeden na całą rolkę)
- Tekst z promptu, font **Bristol** (`fonts/Bristol.otf`), **WIELKIE LITERY**, biały, **bez obrysu** (najwyżej delikatny miękki cień).
- Jeden nagłówek przez całą rolkę, w stałym miejscu u góry strefy (ok. y 240–420). Nie zmienia się.
- Jeśli Ana dostarczy `header.png`, nałóż go 1:1 na cały kadr; domyślnie renderuj Bristol z `fonts/`.

### Napisy do mowy
- **Montserrat Bold**, biały, **bez czarnego obrysu**, miękki cień, ok. **48 px**.
- Pozycja: środek kadru, poniżej twarzy, także przy zoomie nie dotyka ust ani brody (sprawdź na klatkach z zoomem).
- Fragmenty po 2–4 słowa.
- **Napis nie pojawia się, zanim Ana wypowie słowo** (start = początek pierwszego słowa fragmentu).
- **Bez przerw:** jeden napis kończy się dokładnie w chwili, gdy zaczyna się następny.
- Pisownia polska z ogonkami, zgodna z tym, co Ana mówi.
- **Mała naklejka pod napisem (od 9.12.2026, z inspo):** w inspiracji każdy napis mówiony siedzi na malutkiej naklejce (tam grzanka). U Any nie musi to być grzanka, ale taka mała naklejka-podkładka pod napisami to fajny dodatek, który Ana lubi. Dobierz w stylu marki (np. kremowy wycinek, mała karta, drobny przedmiot w beżach/brązach), tę samą przez całą rolkę; nie zasłania twarzy i mieści się w bezpiecznej strefie.

### Kluczowe zdanie
Zdanie podane w prompcie dostaje najmocniejszy akcent: mocniejszy zoom (ok. 1.2×), napis 1 raz większy lub ze słowem-kluczem w Bristolu na żółtej (#FFF0A4) zaokrąglonej ramce, wyraźniejszy efekt dźwiękowy.

### Orzech po hooku (od 7.12.2026, decyzja Any — stosować w każdej rolce mówionej)
Metoda „orzech” (dziennikarskie *nut graf*, z rolki social.magda): zaraz po hooku (pierwsze ~3 s) jedno zdanie, które odpowiada obcej osobie na pytanie „po co mam to oglądać do końca?”. Hook przyciąga uwagę, orzech daje powód, żeby zostać.
- **Schemat:** konkretna sytuacja widza („Jeśli…”) + „pokażę Ci N…” + co z tego będzie. Im konkretniej, tym lepiej; nie „bo poprawi Ci humor”. Przykład: „Jeśli na pytanie o ochronę mówisz »mam coś z pracy«, pokażę Ci 3 pytania, po których wiesz, co ta polisa naprawdę obejmuje.”
- **Treść:** jedno zdanie, najlepiej do ok. 25 słów. Liczby (N) muszą wynikać z rolki, nie z kosmosu; bez gwarancji rezultatu; bez nazw banków i ubezpieczycieli.
- **Skąd:** z pola „Orzech” w prompcie. Gdy puste — w podsumowaniu do akceptu podaj 3 propozycje i czekaj na wybór. Nie wymyślaj liczb, których nie ma w nagraniu.
- **Na ekranie:** komponent `orzech` (`.claude/skills/skill1/components.js`): kremowa zaokrąglona karta jak ramki list, Montserrat Bold brąz, żółty pasek #FFF0A4. Wchodzi zaraz po hooku (ok. 2,5–3,5 s), zostaje do końca tego zdania (maks. ok. 4 s), pop + słyszalny efekt dźwiękowy. Domyślnie `x:120, y:470, w:840` (pod nagłówkiem, w bezpiecznej strefie).
- **Nagrane rolki:** nie nagrywaj od nowa. Jeśli w nagraniu orzech nie pada na głos, jest to napis w 2. kadrze; wtedy sprawdź, czy kolejne zdanie z nagrania z nim nie koliduje.
- **To test:** zapisz w planie, które rolki mają orzech; Ana porównuje % pominięć i średni czas oglądania z rolkami bez orzecha (tydzień po publikacji).
- **Rolki pisane i karuzele:** orzech to wtedy druga plansza/slajd zaraz po hooku (nie ta część skilla, ale ta sama zasada).

### Listy
Gdy Ana wymienia kilka rzeczy: każdy punkt w osobnej **zaokrąglonej, wydłużonej ramce** (kremowa #F3F2EF, półprzezroczysta), w środku: numer, tekst Montserrat Bold brąz #432911, znaczek ✓. Punkty pojawiają się po kolei w chwili, gdy padają, każdy z efektem pop, i zostają do końca listy.

### Liczby
Liczby i kwoty w napisach są zgodne z nagraniem. Przykład liczbowy oznacz gwiazdką * i krótkim przypisem „*przykład orientacyjny” (Montserrat, mały, w strefie).

### Inspiracja z folderu INSPO (dodana 9.12.2026)
Nowy film wzorcowy: rolka mówiona o IKZE i ulgach w PIT (58 s, konto @pralnia_pieniedzy_). Elementy, z których Ana chce czerpać (adaptuj do swojej marki: Bristol, Montserrat, brązy/beże, żółty #FFF0A4; nie kopiuj cudzych tekstów, liczb ani zdjęć):
- **Hook budowany słowami:** duży nagłówek u góry, słowa wchodzą po kolei („Nawet / 3 000 zł / możesz odzyskać / z podatku”), liczba w żółtym akcencie, jedno słowo w kursywnym kroju ozdobnym; początek kolejnego zdania może się „pisać” z kursorem.
- **Plansze na papierze zamiast twarzy:** przy tłumaczeniu obraz przechodzi w pełnoekranową planszę na kremowym, pogniecionym papierze (głos leci dalej): tytuł na żółtej ramce, ikony rysowane kredką (skarbonka, wykres, bank, kalendarz, banknoty), strzałki, elementy pojawiają się po kolei, słupki porównawcze rosną (np. 12% vs 32%). Po planszy powrót do twarzy.
- **Duża liczba na pełną szerokość** w żółtym akcencie w chwili, gdy pada (np. kwota limitu), z efektem dźwiękowym.
- **Naklejki-wycinanki** (zdjęcia zwierząt, postaci) wskakują w rogu na kluczowym słowie, krótko.
- **Drobna adnotacja** (ostrzeżenie o ryzyku, gdy dotyczy inwestowania) i znak z nazwą konta w rogu przez cały film; adnotację dopasuj do compliance Any.
- **Częste cięcia i zmiany zbliżenia** na twarzy, ciągle coś się dzieje.
- **Zakończenie:** makieta karty profilu wjeżdża na ekran, potem wygaszenie do ciemności z logo Instagrama i nazwą konta (patrz też CTA w części 11 i stała naklejka IG).

---

## CZĘŚĆ 7 — NAKLEJKI I WSTAWKI

- **Źródło i hierarchia:** najpierw `stickers/` w projekcie, potem skatalogowane bazy `assets/stickers_ana/` (przez `index.json` — dopasowanie po `slowa`), a jeśli czegoś brakuje, wyszukaj w darmowych bazach (Pexels / Wikimedia Commons) WYŁĄCZNIE realne fotografie w estetyce quiet luxury / minimalist / warm beige & brown (zakaz clipartów, kreskówek, ikon i neonów). Nie generuj obrazów AI.
- **Bez wycinania tła:** każda naklejka to **pełny obrazek** w formie estetycznej karty/wycinka z lekko zaokrąglonymi rogami (`border-radius: 24px`) i delikatnym cieniem (`box-shadow: 0 10px 20px rgba(80,55,40,0.25)`). **Nie używaj `rembg` do naklejek.**
- **Dużo i dynamicznie:** coś dzieje się na ekranie przez cały czas, ale najwyżej 1–2 naklejki naraz i nie więcej niż 2 przy jednym zdaniu.
- **Dosłowne dopasowanie:** naklejka pojawia się w chwili, gdy pada słowo z jej nazwy / słów kluczowych.
- **Ruch:** krótki pop (skala 0→1 z ease-out, ok. 0,2 s), lekki obrót ±3–8°, znika miękko po 1,5–2,5 s.
- **Miejsce:** obok twarzy (lewo/prawo, góra/dół), **nigdy na twarzy**, za każdym razem w innym miejscu — nie wciąż ten sam róg.
- Każde pojawienie się = efekt dźwiękowy (część 5).

---

## CZĘŚĆ 8 — OBRAZ

- **Brak korekcji kolorów.** Ana robi kolory i światło sama. Nie nakładaj LUT-ów, filtrów, wyostrzania ani winiety.
- Zoomy bez utraty ostrości: skaluj z oryginalnej rozdzielczości, bez rozmazania.

### Nagranie ekranu narzędzia (makieta telefonu)
Gdy w rolce pokazujesz nagranie ekranu z jej strony/narzędzia:
- umieść je **w ramce telefonu** (plik `phone_frame.png` dostarcza Ana w folderze projektu; w repo go nie ma — gdy brakuje, poproś o niego),
- gdy telefon jest na ekranie, pokaż logo „finansowy / wieczorek” (jasne litery, bez tła, „wieczorek” duże, o ok. 1/6 węższe niż „finansowy”) u góry lub u dołu strefy (plik `logo_fw.png` od Any),
- **żaden napis ani element nie nachodzi na makietę telefonu**; wszystko w bezpiecznej strefie.

### Cykl Richual (gdy w prompcie podano numer odcinka)
Zamiast statycznego `richual.png` wygeneruj **dynamiczne intro** na bazie szklanej karty `labelPlate` z `.claude/skills/skill1/components.js`:
- paleta marki Any: ciepłe matowe szkło (`#F3F2EF` / `#432911`), akcent pastelowy żółty `#FFF0A4`,
- tytuł zapisany lokalnym fontem **Bristol** (WIELKIE LITERY): `RICHUAL #[NUMER]`,
- pod spodem napis w **Montserrat Bold** (np. „FINANSOWY WIECZOREK” + „Zaobserwuj, żeby nie przegapić kolejnej.”),
- wstaw intro **zaraz po pierwszym zdaniu Any** i **zsynchronizuj z nagraniem głosowym** `assets/richual_intro.wav` (lub `.mp3`/`.mov`) — użyj nagrania Any, nie generuj głosu,
- dodaj efekt dźwiękowy **pop/whoosh** na wejściu karty (syntetyczny, z `sfx_patrycja.py`).

Render intro:
```
python scripts/ana/render_richual_intro.py --episode 04 --out projects/<id>/renders/richual_intro.mp4
```
Skrypt używa `labelPlate`, fontu Bristol, `assets/richual_intro.*` i dokłada whoosh/pop. Intro ma być dynamiczne: szybkie pojawianie się karty, delikatny zoom/uniesienie, efekty dźwiękowe. Nie używaj statycznego obrazka.

---

## CZĘŚĆ 9 — LISTA KONTROLNA PRZED ODDANIEM (wypisz wynik każdego punktu)

- [ ] Transkrypcja GOTOWEGO pliku przeczytana w całości: żadne zdanie nie jest ucięte, każde ma sens, brak powtórek.
- [ ] Brak ciszy między zdaniami i słowami; brak momentów patrzenia poza kamerę.
- [ ] Prędkość 1.1×, głos brzmi jak oryginał (bez metalicznego dźwięku, bez zmiany wysokości), „Richual” brzmi poprawnie.
- [ ] Usta zgadzają się z głosem na początku, w środku i na końcu; audio = wideo (< 1 klatka).
- [ ] Zmiana kadru co 1–2 s, maks. 3–4 przejścia.
- [ ] Jeden nagłówek Bristol WIELKIE LITERY przez całą rolkę.
- [ ] Napisy Montserrat Bold ok. 48 px, białe, bez obrysu, nie wyprzedzają mowy, bez przerw, nie dotykają ust przy zoomie.
- [ ] Kluczowe zdanie wyraźnie wyróżnione.
- [ ] Orzech po hooku: jedno konkretne zdanie „po co oglądać” (schemat: „Jeśli… pokażę Ci N…”), na ekranie 2,5–3,5 s do ok. 4 s, w bezpiecznej strefie, z efektem dźwiękowym; liczby z rolki, bez gwarancji rezultatu.
- [ ] Hook dynamiczny od 1. sekundy; zoomy naprzemiennie push-in/push-out (nie zawsze w jedną stronę).
- [ ] Jeśli jest nagranie ekranu: w ramce telefonu, logo, nic nie nachodzi na makietę.
- [ ] Richual: intro jest (nagranie Any + dynamiczna karta), nie pominięte.
- [ ] Naklejki tylko z `stickers/` / `assets/stickers_ana/`, pełne karty 24px bez wycinania tła, pasują do słów, nie na twarzy, w różnych miejscach, maks. 1–2 naraz.
- [ ] Każdy pojawiający się element ma słyszalny efekt dźwiękowy; efekty ciszej niż głos; brak muzyki.
- [ ] Wszystko w bezpiecznej strefie (sprawdzone na klatkach z ramką).
- [ ] Brak korekcji kolorów.
- [ ] +1 s na końcu.
- [ ] W ostatnich 1.3 s naklejka konta IG `assets/insta_ana.png` z dźwiękiem `follow` (0.25).
- [ ] Eksport: 1080×1920, 30 fps, H.264 (CRF 18), AAC 192 kb/s, plik w `projects/<id>/renders/`.
- [ ] Jakość i rozmiar (decyzja Any z 7.12): NIGDY nie pogarszaj jakości oryginału, rozmiar pliku nie ma znaczenia (135 MB było OK). Finał kodujesz niemal bezstratnie (np. `-crf 14`, ostre skalowanie z 4K, bez wielokrotnego re-kodowania). Wersję lekką (`ffmpeg -i in.mp4 -c:v libx264 -crf 24 -maxrate 5M -bufsize 10M -c:a aac -b:a 128k -movflags +faststart out_lekka.mp4`) robisz tylko jako dodatkowy podgląd, gdy plik się nie ładuje. Finału nie zastępuje.

Jeśli jakikolwiek punkt nie przechodzi, popraw i sprawdź ponownie, zanim pokażesz plik Anie.

---

## CZĘŚĆ 10 — ROLKI PISANE (gdy prompt mówi „rolka pisana”)

Zamiast promptu z części 1 podaj: „Zmontuj rolkę PISANĄ” + klip tła + teksty.
- **Tło:** jedno ciągłe ujęcie, bez cięć i zoomów, spokojna czynność (kawa, laptop, słoik, włosy), ciepłe światło. Ana nie mówi do kamery, twarz zwykle poza kadrem.
- **Nagłówek:** Bristol WIELKIE LITERY, biały, na zaokrąglonej ramce **#FFF0A4**.
- **Tekst:** Montserrat Bold, brąz ok. #704838, na kremowych półprzezroczystych zaokrąglonych ramkach, każda linia w osobnej ramce. Liczby i daty wyróżnione kolorem. Mało tekstu.
- **Kolejność:** elementy pojawiają się po kolei, bez przerw, każdy z efektem dźwiękowym, i zostają do końca.
- Wszystko w bezpiecznej strefie, napisy w górnej i środkowej części kadru (ok. 15–70% wysokości).
- Bez nazw banków i produktów. Przykład liczbowy z przypisem „*przykład orientacyjny”.

---

## CZĘŚĆ 11 — PEŁNA AUTOMATYZACJA Z NAGRANIA

Gdy Ana poda w komendzie TYLKO nazwę pliku wideo (np. `/ana film.mov`), przeanalizuj **całą transkrypcję od początku do końca** i:
0. **Analiza automatyczna:** uruchom `python .claude/skills/skill1/analyze.py work/words2.json work/analysis.json`. Dostajesz `analysis.suggested_plan`: 3 hooki/mastheady, cytat, kwoty (już z gwiazdką i przypisem) oraz CTA. Użyj tego jako bazy `plan.json` i pokaż podsumowanie.
1. **CTA:** wyłap z końcówki nagrania, do jakiego działania zachęca (`obserwuj` / `komentarz` ze słowem kluczowym / `wyslij` / `link w bio` / `zapisz`) i automatycznie przypisz odpowiednią z 5 animowanych grafik CTA. Jeśli w nagraniu nie pada CTA, zaproponuj najlepiej pasujące.
2. **Kwoty:** wyłap wszystkie przykładowe kwoty i sam dodaj gwiazdkę oraz przypis „* przykład poglądowy” (lub „*przykład orientacyjny”).
3. **Podsumowanie przed montażem:** w JEDNYM podsumowaniu przedstaw 3 mocne propozycje hooka/mastheadu, **3 propozycje orzecha** (zdanie po hooku, schemat „Jeśli… pokażę Ci N…”, liczby tylko z nagrania), wybrany cytat/kluczowe zdanie, dobrane naklejki z bazy (przez `index.json`) oraz wykryte CTA — i **poczekaj na „OK”**, zanim wyrenderujesz wideo.

### 5 animowanych CTA (paleta marki + dźwięk)
| CTA | animacja | dźwięk |
|---|---|---|
| `obserwuj` | przycisk „OBSERWUJ” zmieniający się w „OBSERWUJESZ ✓” | `follow` |
| `komentarz` | dymek z wpisującym się słowem kluczowym | `pop` |
| `wyslij` | ikona samolociku IG, lekki wznoszący ruch | `whoosh` |
| `link w bio` | belka ze strzałką przesuwającą się w prawo | `whoosh` |
| `zapisz` | wypełniająca się zakładka bookmark | `pop` |

Implementacja: `.claude/skills/skill1/components.js` → `COMPONENTS.cta({palette:'ana', type, keyword, progress})`. Kolory wyłącznie z palety Any (akcent `#FFF0A4`).

### Stała naklejka IG
W ostatnich **1.3 s** każdej rolki (bezpieczna strefa, nigdy na twarzy) zawsze pokaż z efektem pop stałą naklejkę konta IG `assets/insta_ana.png`, z wygenerowanym efektem `follow` (głośność 0.25).

---

## CZĘŚĆ 12 — SPRZĄTANIE PO AKCEPTACJI

Gdy Ana napisze **„akceptuję”** (lub **„posprzątaj”**), usuń surowe nagranie wideo z tej rolki oraz ciężkie foldery robocze (`work/`, `masks/`, `back/`, `front/`, `main.mov`). **Nigdy** nie usuwaj plików z `assets/`, `fonts/`, `skills/`, `scripts/` ani gotowego `projects/<id>/renders/` (chyba że Ana wyraźnie o to poprosi).

---

## CZEGO NIGDY NIE ROBISZ
- Nie generujesz obrazów, wideo, głosu ani muzyki.
- Nie używasz fontów innych niż Bristol (`fonts/Bristol.otf`) i Montserrat.
- Nie dajesz czarnego obrysu napisom.
- Nie kolorujesz i nie filtrujesz obrazu.
- Nie zostawiasz pauz ani powtórek.
- Nie kładziesz niczego na twarz ani poza bezpieczną strefą.
- Nie wycinasz tła z naklejek (`rembg`) — naklejki to pełne karty 24px.
- Nie oddajesz „wersji roboczej” bez naklejek, efektów i nagłówka — pierwsza wersja jest od razu pełna.
