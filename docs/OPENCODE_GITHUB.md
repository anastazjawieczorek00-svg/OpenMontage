# Montaż rolek z GitHuba (OpenCode)

Workflow: `.github/workflows/opencode.yml`. Działa w chmurze GitHuba, nie na Twoim komputerze.

## Jednorazowa konfiguracja (ok. 5 minut)

1. **Klucz do modelu:** Settings → Secrets and variables → Actions → *New repository secret*
   - `GEMINI_API_KEY` (domyślny model `google/gemini-2.5-flash`, jak w `opencode.json`)
   - albo `ANTHROPIC_API_KEY` i zmienna `OPENCODE_MODEL` = np. `anthropic/claude-sonnet-4-5` (Variables, nie Secrets). Do montażu to lepszy wybór niż Flash.
   - opcjonalnie `ELEVENLABS_API_KEY`, jeśli korzystasz z dźwięków z ElevenLabs.
2. **Włącz Issues:** w forku są domyślnie wyłączone. Settings → General → Features → Issues.
3. Scal PR z tym plikiem do `main` (workflow z komentarzy działa tylko z gałęzi domyślnej).

## Jak to odpalić

**Komentarz** w dowolnym issue (np. jedno stałe issue "Montaż"):

```
/oc zmontuj rolkę mówioną wg skills/creative/ana-reels/SKILL.md
materiał: inbox/rolka1.mov, nagłówek: JAK CZYTAĆ POLISĘ
najpierw podsumowanie do akceptu, bez renderu
```

**Albo ręcznie:** Actions → OpenCode → *Run workflow* → wpisz polecenie (działa też z apki GitHub na telefonie).

Wynik: zakładka Actions → to uruchomienie → **Artifacts** (`rolki-…`, trzymane 7 dni). Przy komentarzu dostajesz odpowiedź z linkiem.

## Materiał źródłowy

- Wrzuć nagranie do folderu `inbox/` w repo (GitHub → Add file → Upload files, limit 25 MB przez przeglądarkę, 100 MB przez git).
- Dłuższe lub cięższe pliki: Git LFS albo link do pliku na dysku z dostępem po URL.
- `projects/` jest w `.gitignore`, więc tam nic nie wrzucaj. Wynik renderu i tak ląduje w Artifacts.

## Ograniczenia, o których warto wiedzieć

- **Fork publicznego repo jest publiczny**, więc wszystko w `inbox/` widzi każdy. Do surowych nagrań lepsze jest prywatne repo (fork nie może być prywatny; trzeba założyć nowe repo i wypchnąć tam kod).
- Każda poprawka to nowe uruchomienie (kilka minut + zużycie klucza API). Zasada z projektu: najpierw podsumowanie do akceptu, potem jeden render.
- Zadania dłuższe niż 60 min kończą się błędem. Silnik odpala się bez GPU i bez podglądu, więc cięższe efekty mogą wyjść wolno.
- Komentarz `/oc` działa tylko od właściciela repo i współpracowników.
