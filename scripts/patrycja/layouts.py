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
    # twarz w ukladzie kanwy (pierwszy kafel)
    s, d = tiles[0]["src"], tiles[0]["dst"]
    sx, sy = d[2] / s[2], d[3] / s[3]
    fc = [round(d[0] + (face[0] - s[0]) * sx), round(d[1] + (face[1] - s[1]) * sy), round(face[2] * sx), round(face[3] * sy)]
    return {"layout": b["layout"], "tiles": tiles, "flash": flash, "xfade": xfade, "face": fc}
