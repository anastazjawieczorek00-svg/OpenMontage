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
MAG_ZOOMS = [1.0, 1.12, 1.24, 1.08, 1.2, 1.04]   # male kroki zoomu (max 0.16): duze skoki wygladaja jak glitch (Ana 07.12.2026)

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
    # plan["layout_map"]: [[t0,t1,"cover|frame|grid|split"],...] - twardy uklad na poziomie ujec (Ana 07.12.2026)
    if plan.get("layout_map"):
        lm = plan["layout_map"]
        flat = []
        for b in blocks:
            for sh in b["shots"]:
                mid = (sh[0] + sh[1]) / 2
                lay = next((m[2] for m in lm if m[0] - 1e-6 <= mid <= m[1] + 1e-6), b["layout"])
                flat.append((sh, lay))
        blocks = []
        for sh, lay in flat:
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
