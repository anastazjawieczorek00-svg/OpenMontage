> ⚠️ **PRZESTARZAŁA KOPIA.** Aktualne zasady montażu Any (w tym „orzech po hooku”) są w `skills/creative/ana-reels/SKILL.md`. Przy sprzeczności wygrywa tamten plik.

# MONTAŻ ROLEK — FINANSOWY WIECZOREK (Ana Wieczorek)
Guideline + prompt dla OpenMontage. Jeden plik. Agent czyta go w całości przed pierwszym cięciem.

---

## CZĘŚĆ 0 — JAK TEGO UŻYĆ (dla Any)

1. Wrzuć ten plik do folderu OpenMontage jako `skills/creative/ana-reels/SKILL.md` (albo po prostu do głównego folderu repo).
2. Przygotuj folder projektu, np. `~/Desktop/Moje SM/CLAUDE/ROLKA_nazwa/`, a w nim:
   - `raw.mov` — surowe nagranie (pion, mówisz do kamery),
   - `stickers/` — naklejki/zdjęcia do tej rolki, nazwane słowem, przy którym mają się pojawić (np. `polisa.png`, `lekarz.jpg`),
   - `fonts/Bristol.otf` — plik fontu Bristol (albo `header.png` z Canvy, przezroczysty 1080×1920),
   - `richual.png` — tylko jeśli to rolka z cyklu Richual,
   - opcjonalnie `lista.txt` — punkty listy, jeśli w rolce wymieniasz kilka rzeczy.
3. Skopiuj PROMPT z części 1, uzupełnij pola w [nawiasach] i wklej agentowi.

---

## CZĘŚĆ 1 — PROMPT (kopiuj i wklej)

```
Przeczytaj w całości plik skills/creative/ana-reels/SKILL.md (MONTAŻ ROLEK — FINANSOWY WIECZOREK) i stosuj go jako nadrzędne zasady. Gdy coś w domyślnych ustawieniach OpenMontage jest z nim sprzeczne, wygrywa ten plik.

Zadanie: zmontuj rolkę MÓWIONĄ na Instagram Reels z mojego nagrania.
Pipeline: Talking Head. Profil wyjścia: Instagram Reels 1080x1920, 30 fps.
Materiały: [ścieżka do folderu projektu]
Nagłówek na całą rolkę (Bristol, WIELKIE LITERY): [TEKST NAGŁÓWKA]
Kluczowe zdanie, które ma najmocniej przyciągnąć uwagę: [zdanie]
Cykl Richual: [tak / nie]
Lista na ekranie: [nie / tak — punkty w lista.txt]

Ograniczenia:
- Tylko moje nagranie i moje naklejki z folderu stickers/. Zero generowania obrazów, wideo, głosu ani muzyki. Budżet: 0 zł.
- Bez korekcji kolorów i bez filtrów. Bez muzyki.
- Nie zmieniaj barwy ani wysokości mojego głosu.

Tryb pracy: zbierz wszystkie decyzje (transkrypcja po cięciach, nagłówek, plan naklejek z czasami, plan zoomów) w JEDNYM podsumowaniu do akceptu, potem renderuj bez kolejnych pytań. Przed oddaniem przejdź całą listę kontrolną z części 9 i wypisz wynik każdego punktu. Gotowy plik zapisz w ~/Downloads jako ROLKA_[nazwa]_v1.mp4.
```

---

## CZĘŚĆ 2 — KONTEKST MARKI (krótko)

- Marka: FINANSOWY WIECZOREK, Ana — doradczyni finansowa, ton spokojny, konkretny, ciepły, „quiet luxury”.
- Odbiorczyni: młode dorosłe kobiety. Rolka ma wyglądać jak premium lifestyle, nie jak reklama ubezpieczeń.
- Paleta: #1A0F00, #432911, #F3F2EF, #ECE7D7, akcent pastelowy żółty **#FFF0A4** (jedyny kolor akcentu). Mięta #C1D6CD tylko w tabelach/ramkach, gdy Ana o nią poprosi.
- Fonty: tylko dwa. **Bristol** (wyróżniki i nagłówek, zawsze WIELKIE LITERY) i **Montserrat** (cała reszta). Żadnych innych.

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
2. **Tnij w ciszy, nie w słowie.** Granice cięć ustawiaj na podstawie znaczników słów (WhisperX, word-level), z marginesem ok. 40–60 ms przed pierwszą i po ostatniej głosce. Nie ucinaj końcówek wyrazów.
3. **Powtórki i poprawki:** jeśli Ana mówi coś kilka razy albo się poprawia, zostaje JEDNA, najlepsza wersja. Wycinaj też zdania, które powtarzają tę samą myśl innymi słowami.
4. **Jeden przekaz na rolkę.** Dygresje wycinasz.
5. **Nigdy nie wycinaj słów niosących sens** (podmiot, kwota, termin, kontekst). Każde zachowane zdanie musi mieć sens samo w sobie.
6. **Wytnij momenty, gdy Ana patrzy poza kamerę** (np. po zakończeniu zdania).
7. **Prędkość:** cała rolka **1.1×** — obraz `setpts=PTS/1.1`, dźwięk `atempo=1.1`. Bez innych zmian tempa i wysokości dźwięku.
8. **Kadr co 1–2 s:** naprzemiennie normalny i lekki zoom ok. 1.1× (na twarz). Przejścia typu punch-in maks. 3–4 na rolkę.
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
- **Każdy element, który pojawia się na ekranie** (naklejka, nagłówek, ramka, punkt listy) ma **wyraźnie słyszalny** efekt: miękki pop, whoosh albo swish.
- Efekty ciszej niż głos (ok. −12 do −16 dB względem głosu), ale słyszalne na telefonie.
- Efekty z biblioteki dźwięków OpenMontage lub wygenerowane syntetycznie; bez muzyki w tle. Muzykę Ana dodaje na Instagramie.

---

## CZĘŚĆ 6 — NAPISY

### Nagłówek (jeden na całą rolkę)
- Tekst z promptu, font **Bristol**, **WIELKIE LITERY**, biały, **bez obrysu** (najwyżej delikatny miękki cień).
- Jeden nagłówek przez całą rolkę, w stałym miejscu u góry strefy (ok. y 240–420). Nie zmienia się.
- Jeśli zamiast fontu jest `header.png`, nałóż go 1:1 na cały kadr.

### Napisy do mowy
- **Montserrat Bold**, biały, **bez czarnego obrysu**, miękki cień, ok. **48 px**.
- Pozycja: środek kadru, poniżej twarzy, także przy zoomie nie dotyka ust ani brody (sprawdź na klatkach z zoomem).
- Fragmenty po 2–4 słowa.
- **Napis nie pojawia się, zanim Ana wypowie słowo** (start = początek pierwszego słowa fragmentu).
- **Bez przerw:** jeden napis kończy się dokładnie w chwili, gdy zaczyna się następny.
- Pisownia polska z ogonkami, zgodna z tym, co Ana mówi.

### Kluczowe zdanie
Zdanie podane w prompcie dostaje najmocniejszy akcent: mocniejszy zoom (ok. 1.2×), napis 1 raz większy lub ze słowem-kluczem w Bristolu na żółtej (#FFF0A4) zaokrąglonej ramce, wyraźniejszy efekt dźwiękowy.

### Listy
Gdy Ana wymienia kilka rzeczy: każdy punkt w osobnej **zaokrąglonej, wydłużonej ramce** (kremowa #F3F2EF, półprzezroczysta), w środku: numer, tekst Montserrat Bold brąz #432911, znaczek ✓. Punkty pojawiają się po kolei w chwili, gdy padają, każdy z efektem pop, i zostają do końca listy.

### Liczby
Liczby i kwoty w napisach są zgodne z nagraniem. Przykład liczbowy oznacz gwiazdką * i krótkim przypisem „*przykład orientacyjny” (Montserrat, mały, w strefie).

---

## CZĘŚĆ 7 — NAKLEJKI I WSTAWKI

- **Źródło:** tylko folder `stickers/`. Nie generuj obrazów AI, nie rysuj własnych naklejek, nie pobieraj z internetu. Jeśli brakuje pasującej naklejki, wypisz w podsumowaniu, jakiej potrzebujesz i przy którym słowie — Ana ją dostarczy.
- **Dużo i dynamicznie:** coś dzieje się na ekranie przez cały czas, ale najwyżej 1–2 naklejki naraz i nie więcej niż 2 przy jednym zdaniu.
- **Dosłowne dopasowanie:** naklejka pojawia się w chwili, gdy pada słowo z jej nazwy pliku.
- **Wygląd:** zdjęcia z łagodnie zaokrąglonymi rogami (promień ok. 24 px) albo czyste wycięcia. Szerokość ok. 280–420 px.
- **Ruch:** krótki pop (skala 0→1 z ease-out, ok. 0,2 s), lekki obrót ±3–8°, znika miękko po 1,5–2,5 s.
- **Miejsce:** obok twarzy (lewo/prawo, góra/dół), **nigdy na twarzy**, za każdym razem w innym miejscu — nie wciąż ten sam róg.
- Każde pojawienie się = efekt dźwiękowy (część 5).

---

## CZĘŚĆ 8 — OBRAZ

- **Brak korekcji kolorów.** Ana robi kolory i światło sama. Nie nakładaj LUT-ów, filtrów, wyostrzania ani winiety.
- Zoomy bez utraty ostrości: skaluj z oryginalnej rozdzielczości, bez rozmazania.

### Cykl Richual (gdy w prompcie „tak”)
Zaraz po pierwszym zdaniu Any wstaw intro: grafika `richual.png` z efektem pop + napis (Montserrat Bold, białe, w strefie):
„To kolejna rolka z cyklu Richual, gdzie robimy wspólnie jedną małą rzecz, która zbliża nas do bezpieczeństwa finansowego. Zaobserwuj, żeby nie przegapić kolejnej.”
Intro ma być dynamiczne: szybkie pojawianie się, zoom, efekty dźwiękowe. Jeśli Ana nagrała intro głosem, użyj jej nagrania; nie generuj głosu.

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
- [ ] Naklejki tylko ze `stickers/`, pasują do słów, nie na twarzy, w różnych miejscach, maks. 1–2 naraz.
- [ ] Każdy pojawiający się element ma słyszalny efekt dźwiękowy; efekty ciszej niż głos; brak muzyki.
- [ ] Wszystko w bezpiecznej strefie (sprawdzone na klatkach z ramką).
- [ ] Brak korekcji kolorów.
- [ ] +1 s na końcu.
- [ ] Eksport: 1080×1920, 30 fps, H.264 (CRF 18), AAC 192 kb/s, plik w ~/Downloads.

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

## CZEGO NIGDY NIE ROBISZ
- Nie generujesz obrazów, wideo, głosu ani muzyki.
- Nie używasz fontów innych niż Bristol i Montserrat.
- Nie dajesz czarnego obrysu napisom.
- Nie kolorujesz i nie filtrujesz obrazu.
- Nie zostawiasz pauz ani powtórek.
- Nie kładziesz niczego na twarz ani poza bezpieczną strefę.
- Nie oddajesz „wersji roboczej” bez naklejek, efektów i nagłówka — pierwsza wersja jest od razu pełna.
