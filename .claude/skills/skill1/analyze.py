#!/usr/bin/env python3
"""
analyze.py - automatyczna analiza transkrypcji (words2.json) dla rolek Any i Patrycji.

Wykrywa: CTA, kwoty (z automatyczna gwiazdka + przypisem), kandydatow na hook/masthead,
kandydatow na pull quote. Nie renderuje - zapisuje `analysis.json` i drukuje podsumowanie
do zatwierdzenia przez czlowieka ("OK").

usage:
  python analyze.py WORK/words2.json WORK/analysis.json [--min-hook 3] [--lang pl]
"""
import sys, os, json, re, argparse

CTA_PATTERNS = [
    (r"\bobserwuj\b|\bobserwujcie\b|\bzaobserwuj\b", "obserwuj"),
    (r"\bkomentarz\b|\bkomentuj\b|\bnapisz\b|\bnapiszcie\b", "komentarz"),
    (r"\bwy[sś]lij\b|\bwy[sś]lijcie\b|\bpriv\b|\bwiadomo[sś][cć]\b", "wyslij"),
    (r"\blink\b.{0,12}\bbio\b|\blink w bio\b|\bbio\b", "link_w_bio"),
    (r"\bzapisz\b|\bzapiszcie\b|\bzachowaj\b|\bzapisz na p[oó][zź]niej\b", "zapisz"),
]
CTA_RE = [(re.compile(p, re.I), k) for p, k in CTA_PATTERNS]

AMOUNT_RE = re.compile(
    r"(\d[\d\s.,]*)\s*(z[lł]|zl|tys\.?|tysi[eę]cy|tysi[aą]c|mln|milion[a-ząćęłńóśźż]*|procent|%)", re.I)
NUMWORDS = {
    "jeden": 1, "jedna": 1, "jedno": 1, "dwa": 2, "dwie": 2, "trzy": 3, "cztery": 4,
    "pięć": 5, "piec": 5, "sześć": 6, "szesc": 6, "siedem": 7, "osiem": 8,
    "dziewięć": 9, "dziewiec": 9, "dziesięć": 10, "dziesiec": 10,
    "jedenaście": 11, "jedenascie": 11, "dwanaście": 12, "dwanascie": 12,
    "trzynaście": 13, "trzynascie": 13, "czternaście": 14, "czternascie": 14,
    "piętnaście": 15, "pietnascie": 15, "szesnaście": 16, "szesnascie": 16,
    "siedemnaście": 17, "siedemnascie": 17, "osiemnaście": 18, "osiemnascie": 18,
    "dziewiętnaście": 19, "dziewietnascie": 19,
    "dwadzieścia": 20, "dwadziescia": 20, "trzydzieści": 30, "trzydziesci": 30,
    "czterdzieści": 40, "czterdziesci": 40, "pięćdziesiąt": 50, "piecdziesiat": 50,
    "sześćdziesiąt": 60, "szescdziesiat": 60, "siedemdziesiąt": 70, "siedemdziesiat": 70,
    "osiemdziesiąt": 80, "osiemdziesiat": 80, "dziewięćdziesiąt": 90, "dziewiecdziesiat": 90,
    "sto": 100, "dwieście": 200, "dwiescie": 200, "trzysta": 300, "czterysta": 400,
    "pięćset": 500, "piecset": 500, "sześćset": 600, "szescset": 600,
    "siedemset": 700, "osiemset": 800, "dziewięćset": 900, "dziewiecset": 900,
}
THOUSANDS = {"tysiąc", "tysiac", "tysiące", "tysiace", "tysięcy", "tysiecy", "tysiąca", "tysiaca"}
MILLIONS = {"milion", "miliony", "milionów", "milionow", "miliona"}
CURRENCY_TAIL = {"zł", "zl", "złoty", "zloty", "złote", "zlote", "złotych", "zlotych", "złotego", "zlotego",
                 "procent", "procenty", "procentów", "procentow", "%"}

def parse_pl_number(tokens):
    total, cur = 0, 0
    for t in tokens:
        if t in NUMWORDS:
            cur += NUMWORDS[t]
        elif t in THOUSANDS:
            cur = (cur or 1) * 1000; total += cur; cur = 0
        elif t in MILLIONS:
            cur = (cur or 1) * 1000000; total += cur; cur = 0
    return total + cur
HOOK_BOOST = ["najważniejsze", "najwazniejsze", "błąd", "blad", "nigdy", "zawsze", "tylko", "dlaczego",
              "jak", "ile", "czy", "problem", "prawda", "mit", "sekret", "trik", "uwaga"]
QUOTE_BOOST = ["?", "tylko", "nigdy", "zawsze", "nie", "warto", "musisz", "prawda", "wystarczy"]


def sentences(words, gap=0.6):
    if not words:
        return []
    out = [[words[0][0], words[0][1], [words[0][2]]]]
    for w in words[1:]:
        if w[0] - out[-1][1] > gap or re.search(r"[.!?]$", out[-1][2][-1] or ""):
            out.append([w[0], w[1], [w[2]]])
        else:
            out[-1][1] = w[1]; out[-1][2].append(w[2])
    res = []
    for s, e, ws in out:
        txt = " ".join(x for x in ws if x).strip()
        if txt:
            res.append({"t0": round(s, 3), "t1": round(e, 3), "text": txt, "words": [x for x in ws if x]})
    return res


def norm(s):
    return re.sub(r"\s+", " ", s.strip())


def detect_cta(sents):
    res, seen = [], set()
    for s in sents:
        for rx, kind in CTA_RE:
            if rx.search(s["text"]) and kind not in seen:
                res.append({"t0": s["t0"], "t1": s["t1"], "kind": kind, "text": s["text"]})
                seen.add(kind)
    return res


def detect_amounts(sents, dur):
    res = []
    for s in sents:
        txt = s["text"]
        m = AMOUNT_RE.search(txt)
        found = None
        if m:
            found = norm(m.group(1)) + " " + m.group(2).upper().replace("ZL", "ZŁ")
        else:
            toks = re.findall(r"[a-ząćęłńóśźż]+|%", txt.lower())
            for i, t in enumerate(toks):
                if t in NUMWORDS or t in THOUSANDS or t in MILLIONS:
                    j = i
                    while j < len(toks) and (toks[j] in NUMWORDS or toks[j] in THOUSANDS or toks[j] in MILLIONS):
                        j += 1
                    total = parse_pl_number(toks[i:j])
                    if total and j < len(toks) and toks[j] in CURRENCY_TAIL:
                        found = f"{total} {toks[j].upper()}"; break
        if found:
            res.append({"t0": s["t0"], "t1": s["t1"], "text": found + " *", "label": "przykład",
                        "words": s["words"], "footnote": "* przykład poglądowy"})
    # deduplikuj po tekscie
    ded, seen = [], set()
    for a in res:
        k = a["text"]
        if k not in seen:
            ded.append(a); seen.add(k)
    return ded


def score_hook(s):
    t = s["text"].lower()
    sc = 0
    if re.search(r"\d", t): sc += 2
    if "?" in s["text"]: sc += 2
    if any(b in t for b in HOOK_BOOST): sc += 1
    n = len(s["words"])
    if 4 <= n <= 14: sc += 1
    return sc


def score_quote(s, dur):
    t = s["text"].lower()
    sc = 0
    if any(b in t for b in QUOTE_BOOST): sc += 2
    if re.search(r"\d", t): sc += 1
    n = len(s["words"])
    if 5 <= n <= 13: sc += 2
    if 0.2 * dur <= s["t0"] <= 0.85 * dur: sc += 1
    return sc


def masthead(s, maxlen=34):
    words = [w for w in re.split(r"\s+", s["text"]) if w]
    out = []
    for w in words:
        if len(" ".join(out + [w])) > maxlen:
            break
        out.append(w)
    return " ".join(out).upper().strip(" .,!?:;")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("words"); ap.add_argument("out")
    ap.add_argument("--min-hook", type=int, default=3)
    ap.add_argument("--lang", default="pl")
    a = ap.parse_args()
    words = [w for w in json.load(open(a.words, encoding="utf-8")) if w[1] > w[0]]
    if not words:
        sys.exit("brak slow w " + a.words)
    dur = max(w[1] for w in words)
    sents = sentences(words)
    ctas = detect_cta(sents)
    amounts = detect_amounts(sents, dur)
    hooks = sorted(sents, key=score_hook, reverse=True)[:max(a.min_hook, 3)]
    quotes = sorted([s for s in sents if 5 <= len(s["words"]) <= 13], key=lambda s: score_quote(s, dur), reverse=True)[:3]
    analysis = {
        "duration": round(dur, 3),
        "sentences": len(sents),
        "cta": ctas,
        "amounts": amounts,
        "hooks": [{"t0": h["t0"], "t1": h["t1"], "text": h["text"], "masthead": masthead(h)} for h in hooks],
        "quotes": [{"t0": q["t0"], "t1": q["t1"], "text": q["text"], "words": q["words"]} for q in quotes],
        "suggested_plan": {
            "duration": round(dur, 3),
            "header": {"text": masthead(hooks[0]) if hooks else "", "font": "Bristol"},
            "quotes": [{"t0": quotes[0]["t0"], "t1": quotes[0]["t1"], "words": quotes[0]["words"],
                        "text": quotes[0]["text"]}] if quotes else [],
            "amounts": amounts,
            "cta": {"t0": max(0.0, round(dur - 2.0, 2)), "t1": round(dur, 2),
                    "type": ctas[0]["kind"] if ctas else "obserwuj"},
            "footnote": "* przykład poglądowy" if amounts else None,
        },
    }
    json.dump(analysis, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print(f"ANALIZA: {dur:.1f}s, {len(sents)} zdań\n")
    print("3 HOOKI / MASTHEADY:")
    for i, h in enumerate(analysis["hooks"], 1):
        print(f"  {i}. [{h['t0']:.1f}-{h['t1']:.1f}] {h['masthead']}   („{h['text']}”)")
    print("\nCYTAT:")
    for q in analysis["quotes"][:2]:
        print(f"  [{q['t0']:.1f}-{q['t1']:.1f}] „{q['text']}”")
    print("\nKWOTY:")
    for x in amounts:
        print(f"  [{x['t0']:.1f}-{x['t1']:.1f}] {x['text']}  ({x.get('label', '')})")
    if not amounts:
        print("  (brak)")
    print("\nCTA:")
    for c in ctas:
        print(f"  [{c['t0']:.1f}-{c['t1']:.1f}] {c['kind']}: „{c['text']}”")
    if not ctas:
        print("  (brak - zaproponuj jedno z 5: obserwuj/komentarz/wyslij/link_w_bio/zapisz)")
    print("\nZapisz decyzje w plan.json i poczekaj na OK przed renderem.")


if __name__ == "__main__":
    main()
