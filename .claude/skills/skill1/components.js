/* components.js - wspolne komponenty PROMPTO / skill1 dla OpenMontage (Linux).
 *
 * Bez zaleznosci: zwykly JS, dziala w przegladarce (window.COMPONENTS) i w Node (module.exports).
 * Kazda funkcja zwraca string HTML gotowy do wstawienia w kontener 1080x1920.
 *
 * Palety marek:
 *   ana       - FINANSOWY WIECZOREK (Ana): cieple matowe szklo #F3F2EF / #432911, akcent #FFF0A4
 *   patrycja  - MAGAZINE (Patrycja): krem #fffbef, papier #f7f3e8, braz #735945, wino #6e0000
 *
 * Komponenty: labelPlate, behindHead, checklist, orzech, timeline, layers, duoCards, cta
 */
(function (global) {
  const PALETTES = {
    ana: {
      name: 'ana',
      ink: '#1A0F00',
      brown: '#432911',
      glass: '#F3F2EF',
      cream: '#ECE7D7',
      accent: '#FFF0A4',
      mint: '#C1D6CD',
      text: '#432911',
      titleFont: "'Bristol', serif",
      bodyFont: "'Montserrat', sans-serif",
      radius: 28,
      shadow: '0 24px 60px rgba(67,41,17,.22)',
    },
    patrycja: {
      name: 'patrycja',
      ink: '#6e0000',
      brown: '#735945',
      glass: '#fffbef',
      cream: '#f7f3e8',
      accent: '#6e0000',
      mint: '#f7f3e8',
      text: '#735945',
      titleFont: "'Montserrat', sans-serif",
      bodyFont: "'Montserrat', sans-serif",
      radius: 24,
      shadow: '0 18px 40px rgba(80,55,40,.25)',
    },
  };

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function pal(name) { return PALETTES[name] || PALETTES.ana; }
  function clamp(x, a, b) { a = a == null ? 0 : a; b = b == null ? 1 : b; return Math.max(a, Math.min(b, x)); }
  function easeOut(x) { x = clamp(x); return 1 - Math.pow(1 - x, 3); }

  /* labelPlate - szklana karta (Richual intro, CTA, tytuly). progress 0..1 steruje animacja. */
  function labelPlate(o) {
    o = o || {};
    const p = pal(o.palette);
    const prog = clamp(o.progress == null ? 1 : o.progress);
    const e = easeOut(prog);
    const w = o.width || 860;
    const title = esc(o.title || 'RICHUAL');
    const subtitle = esc(o.subtitle || '');
    const kicker = esc(o.kicker || 'FINANSOWY WIECZOREK');
    const accentH = 10;
    return `
    <div class="labelPlate" style="position:absolute;left:${(1080 - w) / 2}px;top:${o.y || 600}px;width:${w}px;
      background:${p.glass};background:linear-gradient(135deg, rgba(255,255,255,.62), ${p.glass} 55%, rgba(243,242,239,.9));
      border:2px solid rgba(255,255,255,.72);border-radius:${p.radius}px;
      box-shadow:${p.shadow};backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);
      padding:44px 54px 50px;overflow:hidden;
      opacity:${clamp(prog * 1.6)};transform:translateY(${(1 - e) * 40}px) scale(${0.94 + 0.06 * e});">
      <div style="position:absolute;left:0;top:0;height:100%;width:${Math.round(e * 100)}%;background:${p.accent};opacity:.18"></div>
      <div style="position:relative">
        <div style="font:700 22px/1 ${p.bodyFont};letter-spacing:.34em;color:${p.brown};opacity:.75;text-transform:uppercase">${kicker}</div>
        <div style="height:${accentH}px;width:${Math.round(e * 150)}px;background:${p.accent};border-radius:999px;margin:18px 0 22px"></div>
        <div style="font:400 ${o.titleSize || 92}px/0.98 ${p.titleFont};letter-spacing:.02em;color:${p.ink};text-transform:uppercase">${title}</div>
        ${subtitle ? `<div style="margin-top:20px;font:800 34px/1.2 ${p.bodyFont};color:${p.brown};opacity:${clamp((prog - .3) / .7)}">${subtitle}</div>` : ''}
        ${o.footer ? `<div style="margin-top:26px;font:700 22px/1.3 ${p.bodyFont};letter-spacing:.06em;color:${p.brown};opacity:.8">${esc(o.footer)}</div>` : ''}
      </div>
    </div>`;
  }

  /* behindHead - karta za glowa mowcy (przemalowana na palete) */
  function behindHead(o) {
    o = o || {};
    const p = pal(o.palette);
    return `<div class="behind-head" style="position:absolute;left:${o.x || 90}px;top:${o.y || 430}px;width:${o.w || 900}px;height:${o.h || 760}px;
      border-radius:${p.radius}px;background:${o.fill || p.glass};opacity:${o.opacity == null ? .92 : o.opacity};
      box-shadow:${p.shadow};border:2px solid ${p.accent}55;"></div>`;
  }

  /* checklist - punkty listy z numerem i haczykiem */
  function checklist(o) {
    o = o || {};
    const p = pal(o.palette);
    const items = (o.items || []).map((it, i) => {
      const txt = typeof it === 'string' ? it : it.text;
      const on = typeof it === 'object' && it.on != null ? !!it.on : true;
      return `<div style="display:flex;align-items:center;gap:18px;margin:12px 0;opacity:${on ? 1 : .35}">
        <div style="min-width:52px;height:52px;border-radius:14px;background:${p.accent};color:${p.ink};
          font:800 26px/52px ${p.bodyFont};text-align:center">${i + 1}</div>
        <div style="flex:1;font:800 34px/1.15 ${p.bodyFont};color:${p.text}">${esc(txt)}</div>
        <div style="font:800 34px/1 ${p.bodyFont};color:${p.ink}">✓</div>
      </div>`;
    }).join('');
    return `<div class="checklist" style="position:absolute;left:${o.x || 120}px;top:${o.y || 900}px;width:${o.w || 840}px;
      background:${p.glass};border-radius:${p.radius}px;box-shadow:${p.shadow};padding:26px 34px;border:2px solid ${p.accent}55">${items}</div>`;
  }

  /* orzech - zdanie "po co to ogladac" tuz po hooku (nut graf), napis w 2. kadrze rolki.
   * Styl jak ramki list (kremowa karta, Montserrat Bold, braz), bez numeru i haczyka.
   * Bezpieczna strefa: x 113-972, y 218-1538, tekst <= 850 px.
   * opcje: text (wymagane), x (domyslnie 120), y (domyslnie 470), w (domyslnie 840), size (domyslnie 40). */
  function orzech(o) {
    o = o || {};
    const p = pal(o.palette);
    const prog = clamp(o.progress == null ? 1 : o.progress);
    const e = easeOut(prog);
    return `<div class="orzech" style="position:absolute;left:${o.x == null ? 120 : o.x}px;top:${o.y == null ? 470 : o.y}px;width:${o.w || 840}px;
      background:${p.glass};background:linear-gradient(135deg, rgba(255,255,255,.7), ${p.glass} 60%, rgba(243,242,239,.92));
      border-radius:${p.radius}px;border:2px solid ${p.accent};box-shadow:${p.shadow};padding:26px 34px 30px;
      opacity:${clamp(prog * 1.6)};transform:translateY(${(1 - e) * 28}px) scale(${0.95 + 0.05 * e});">
      <div style="height:8px;width:${Math.round(e * 110)}px;background:${p.accent};border-radius:999px;margin:0 0 16px"></div>
      <div style="font:800 ${o.size || 40}px/1.22 ${p.bodyFont};color:${p.text}">${esc(o.text || '')}</div>
    </div>`;
  }

  /* timeline - pozioma os z punktami */
  function timeline(o) {
    o = o || {};
    const p = pal(o.palette);
    const pts = o.points || [];
    const nodes = pts.map((pt, i) => {
      const x = pts.length > 1 ? (i / (pts.length - 1)) * 100 : 50;
      return `<div style="position:absolute;left:${x}%;top:0;transform:translateX(-50%);text-align:center;width:200px">
        <div style="width:28px;height:28px;border-radius:50%;background:${p.accent};border:4px solid ${p.glass};margin:0 auto;box-shadow:0 4px 12px rgba(0,0,0,.15)"></div>
        <div style="margin-top:14px;font:800 24px/1.15 ${p.bodyFont};color:${p.text}">${esc(typeof pt === 'string' ? pt : pt.label)}</div>
      </div>`;
    }).join('');
    return `<div class="timeline" style="position:absolute;left:${o.x || 110}px;top:${o.y || 950}px;width:${o.w || 860}px;height:200px">
      <div style="position:absolute;left:0;right:0;top:14px;height:6px;border-radius:999px;background:${p.accent}"></div>${nodes}</div>`;
  }

  /* layers - stos warstw / kafelkow */
  function layers(o) {
    o = o || {};
    const p = pal(o.palette);
    const rows = (o.items || []).map((it, i) => `<div style="margin:10px 0;padding:18px 24px;border-radius:16px;
      background:${i % 2 ? p.cream : p.glass};box-shadow:0 8px 18px rgba(0,0,0,.10);
      font:800 30px/1.15 ${p.bodyFont};color:${p.text}">${esc(typeof it === 'string' ? it : it.text)}</div>`).join('');
    return `<div class="layers" style="position:absolute;left:${o.x || 120}px;top:${o.y || 820}px;width:${o.w || 840}px;
      background:${p.glass};border-radius:${p.radius}px;padding:26px;box-shadow:${p.shadow};border:2px solid ${p.accent}55">${rows}</div>`;
  }

  /* duoCards - dwie karty obok siebie */
  function duoCards(o) {
    o = o || {};
    const p = pal(o.palette);
    const card = (c, i) => `<div style="flex:1;background:${i ? p.accent : p.glass};border-radius:${p.radius}px;padding:30px;
      box-shadow:${p.shadow};border:2px solid ${p.accent}55">
      <div style="font:800 28px/1.1 ${p.bodyFont};letter-spacing:.08em;color:${p.brown};text-transform:uppercase">${esc(c.kicker || '')}</div>
      <div style="margin-top:12px;font:400 54px/1 ${p.titleFont};color:${p.ink}">${esc(c.title || '')}</div>
      <div style="margin-top:12px;font:700 26px/1.25 ${p.bodyFont};color:${p.text}">${esc(c.text || '')}</div>
    </div>`;
    const cs = o.cards || [{}, {}];
    return `<div class="duo-cards" style="position:absolute;left:${o.x || 90}px;top:${o.y || 800}px;width:${o.w || 900}px;display:flex;gap:24px">
      ${card(cs[0] || {}, 0)}${card(cs[1] || {}, 1)}</div>`;
  }

  /* cta - 5 minimalistycznych animacji CTA, paleta-driven. progress 0..1. */
  function cta(o) {
    o = o || {};
    const p = pal(o.palette);
    const type = String(o.type || 'obserwuj').toLowerCase().replace(/[\s-]+/g, '_');
    const prog = clamp(o.progress == null ? 1 : o.progress);
    const e = easeOut(prog);
    const wrap = (inner) => `<div class="cta-wrap" style="position:absolute;left:${o.x == null ? 0 : o.x}px;
      top:${o.y == null ? 1560 : o.y}px;width:${o.w || 1080}px;display:flex;justify-content:center;pointer-events:none">${inner}</div>`;
    const box = `display:inline-flex;align-items:center;gap:16px;background:${p.glass};border:3px solid ${p.accent};
      border-radius:18px;padding:18px 32px;box-shadow:${p.shadow};font:800 40px/1 ${p.bodyFont};color:${p.ink};
      letter-spacing:.06em;transform:scale(${0.88 + 0.12 * e});opacity:${clamp(prog * 1.6)};`;
    if (type === 'obserwuj' || type === 'follow') {
      const done = prog > 0.6;
      return wrap(`<div class="cta-${type}" style="${box}">${done ? 'OBSERWUJESZ <span style="font-size:1.15em">✓</span>' : 'OBSERWUJ'}</div>`);
    }
    if (type === 'komentarz' || type === 'comment') {
      const kw = String(o.keyword || 'SŁOWO').toUpperCase();
      const n = Math.floor(clamp((prog - 0.15) / 0.85) * kw.length);
      return wrap(`<div class="cta-${type}" style="${box};border-radius:28px 28px 28px 8px"><svg width="38" height="38" viewBox="0 0 24 24"><path d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4V5a2 2 0 0 1 2-2z" fill="none" stroke="${p.ink}" stroke-width="2.2"/></svg> <span>${esc(kw.slice(0, n))}<span style="visibility:hidden">${esc(kw.slice(n))}</span></span></div>`);
    }
    if (type === 'wyslij' || type === 'wyślij' || type === 'send') {
      const fly = clamp((prog - 0.35) / 0.65);
      return wrap(`<div class="cta-${type}" style="${box}"><svg width="40" height="40" viewBox="0 0 24 24" style="transform:translate(${fly * 12}px,${-fly * 8}px) rotate(${-fly * 14}deg)"><path d="M3 11l18-8-8 18-2-7-8-3z" fill="${p.ink}"/></svg> WYŚLIJ</div>`);
    }
    if (type === 'link_w_bio' || type === 'link' || type === 'bio') {
      return wrap(`<div class="cta-${type}" style="${box};min-width:460px;justify-content:space-between">LINK W BIO <span style="display:inline-block;transform:translateX(${e * 18}px);font-size:1.2em">→</span></div>`);
    }
    if (type === 'zapisz' || type === 'save') {
      const fill = clamp(prog / 0.85);
      return wrap(`<div class="cta-${type}" style="${box}"><svg width="32" height="38" viewBox="0 0 24 28"><rect x="3" y="2" width="18" height="24" rx="3" fill="none" stroke="${p.ink}" stroke-width="2.4"/><rect x="5.2" y="${26 - 21 * fill}" width="13.6" height="${21 * fill}" rx="1.5" fill="${p.ink}"/></svg> ZAPISZ</div>`);
    }
    return '';
  }

  const COMPONENTS = { palettes: PALETTES, palette: pal, esc: esc, clamp: clamp, easeOut: easeOut,
    labelPlate: labelPlate, behindHead: behindHead, checklist: checklist, timeline: timeline,
    layers: layers, duoCards: duoCards, cta: cta, orzech: orzech };
  if (typeof module !== 'undefined' && module.exports) module.exports = COMPONENTS;
  global.COMPONENTS = COMPONENTS;
})(typeof window !== 'undefined' ? window : globalThis);
