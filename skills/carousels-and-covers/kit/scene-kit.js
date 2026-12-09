// Shared helpers for carousel cards and covers. Everything is a pure function of time t (s), so stills, motion
// frames and checks all evaluate the same code. Colours come from brand.css (CSS variables) and brand.js.
(function () {
  const K = {};
  K.clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  K.seg = (t, a, b) => K.clamp((t - a) / (b - a));
  K.lerp = (a, b, p) => a + (b - a) * p;
  K.outExpo = p => (p >= 1 ? 1 : 1 - Math.pow(2, -10 * p));
  K.outCubic = p => 1 - Math.pow(1 - p, 3);
  K.inOutCubic = p => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
  K.outBack = p => { const s = 1.5; return 1 + (s + 1) * Math.pow(p - 1, 3) + s * Math.pow(p - 1, 2); };
  K.px = v => Math.round(v) + 'px';
  K.css = name => getComputedStyle(document.documentElement).getPropertyValue('--' + name).trim();
  K.el = (cls, style, html = '', parent = document.body) => {
    const e = document.createElement('div'); e.className = cls; Object.assign(e.style, style || {}); e.innerHTML = html;
    parent.appendChild(e); return e;
  };
  K.rng = seed => { let s = seed >>> 0 || 1; return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return ((s >>> 0) % 100000) / 100000; }; };
  K.params = Object.fromEntries(new URLSearchParams(location.search));
  K.logo = (h, colour) => (window.brandLogo ? window.brandLogo(h, colour || K.css('ink')) : '');
  K.mark = (h, colour) => (window.brandMark ? window.brandMark(h, colour || K.css('ink')) : '');
  // *word* -> italic stressed word, **word** -> bold
  K.rich = s => String(s).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\*([^*]+)\*/g, '<i>$1</i>');

  // ---- build-ins (call every frame with the current t)
  K.pop = (e, t, t0, base = '') => { const p = K.seg(t, t0, t0 + 0.4); e.style.opacity = K.clamp(p * 3); e.style.transform = `${base} scale(${0.6 + 0.4 * K.outBack(p)})`; };
  K.blurIn = (e, t, t0, dy = 24) => { const p = K.outCubic(K.seg(t, t0, t0 + 0.6)); e.style.opacity = p; e.style.filter = p >= 1 ? 'none' : `blur(${(1 - p) * 14}px)`; e.style.transform = `translateY(${(1 - p) * dy}px)`; };
  K.riseIn = (e, t, t0, dy = 40, d = 0.7) => { const p = K.outExpo(K.seg(t, t0, t0 + d)); e.style.opacity = p; e.style.transform = `translateY(${(1 - p) * dy}px)`; };
  K.reveal = (g, t, t0, w, h) => { const p = K.outExpo(K.seg(t, t0, t0 + 0.8)); g.style.clipPath = p >= 1 ? 'none' : `polygon(-40px -40px, ${w + 200}px -40px, ${w + 200}px ${p * h}px, -40px ${p * h}px)`; };

  // ---- icons (stroke icons at 1em)
  K.I = {
    check: '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 12l5 5L20 6"/></svg>',
    cross: '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>',
    bars: '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2"/></svg>',
    plus: '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
    spark: '<svg class="i" viewBox="-15 -15 30 30"><path fill="currentColor" d="M0,-14 C1.6,-4.5 4.5,-1.6 14,0 C4.5,1.6 1.6,4.5 0,14 C-1.6,4.5 -4.5,1.6 -14,0 C-4.5,-1.6 -1.6,-4.5 0,-14Z"/></svg>',
    redo: '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>',
    note: '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>',
    file: '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H6v18h12V7z"/><path d="M14 3v4h4"/></svg>',
  };

  // ---- lane: a pill-shaped track with a label and live bars. kind: problem | fix | field | soft
  // problem = ink track with white bars, fix = accent track with ink bars, field = accent_2, soft = accent_3 with strong bars
  K.LANE = {
    problem: ['ink', 'white'], fix: ['accent', 'ink'], field: ['accent-2', 'ink'], soft: ['accent-3', 'accent-3-strong'],
  };
  K.lane = (parent, x, y, w, h, o, seed = 7) => {
    const [bg, bar] = K.LANE[o.kind] || K.LANE.field;
    const fs = h * 0.34, pad = h * 0.26;
    const L = K.el('lane', { left: K.px(x), top: K.px(y), width: K.px(w), height: K.px(h), background: `var(--${bg})`,
      color: o.kind === 'problem' ? 'var(--white)' : 'var(--ink)', padding: `0 ${pad * 0.7}px 0 ${pad}px`, fontSize: K.px(fs) }, '', parent);
    const lab = K.el('ll', {}, (o.icon ? K.I[o.icon] || '' : '') + (o.label || ''), L);
    const lw = Math.max(w * 0.3, lab.offsetWidth + pad); lab.style.width = K.px(lw);
    const tr = K.el('tr', {}, '', L);
    const pitch = Math.max(8, h * 0.17), bw = Math.max(4, h * 0.075);
    const chipW = o.chip ? fs * 0.56 * o.chip.length + fs * 2.2 : 0;
    const n = Math.max(4, Math.floor((w - lw - pad - chipW) / pitch));
    const row = K.el('a', { left: '0', top: '0', height: '100%', display: 'flex', alignItems: 'center', gap: K.px(pitch - bw) }, '', tr);
    const r = K.rng(seed), bars = [];
    for (let i = 0; i < n; i++) {
      const b = document.createElement('i'); b.style.width = K.px(bw); b.style.background = `var(--${bar})`; row.appendChild(b);
      const gap = o.speech && (i % 13) >= 9;
      bars.push({ b, base: gap ? 0.05 : 0.35 + 0.65 * r(), ph: r() * 6.28, sp: 3 + r() * 5, gap });
    }
    let chip = null;
    if (o.chip) chip = K.el('chip', { right: K.px(pad * 0.4), height: '72%', background: o.chipBg ? `var(--${o.chipBg})` : 'var(--white)',
      color: 'var(--ink)', fontSize: K.px(fs * 0.82), transform: 'translateY(-50%)' }, o.chip, L);
    const set = (t, amp = 1, reveal = 1) => bars.forEach((q, i) => {
      const on = i < reveal * bars.length, v = q.gap ? q.base : q.base * (0.6 + 0.4 * Math.sin(t * q.sp + q.ph));
      q.b.style.height = K.px(Math.max(3, (on ? v * amp : 0) * (h - h * 0.3))); q.b.style.opacity = on ? 1 : 0;
    });
    set(0);
    return { L, chip, set, h };
  };

  // ---- callout on a picture: dot on the subject, ring, white leader, pill. Positions as shares of the box.
  K.callout = (G, vw, vh, o) => {
    const X = u => u * vw, Y = v => v * vh, ph = Y(o.pill[3] - o.pill[2]);
    const dx = X(o.dot[0]), dy = Y(o.dot[1]), dr = ph * 0.14;
    const svg = K.el('a', { left: '0', top: '0', width: K.px(vw), height: K.px(vh) },
      `<svg width="${vw}" height="${vh}" style="position:absolute;left:0;top:0;overflow:visible"><path d="M ${dx} ${dy} L ${X(o.elbow[0])} ${Y(o.elbow[1])} L ${X(o.pill[0]) + 2} ${Y(o.elbow[1])}" fill="none" stroke="#fff" stroke-width="${Math.max(2, ph * 0.036)}" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>`, G);
    const dot = K.el('a', { left: K.px(dx - dr), top: K.px(dy - dr), width: K.px(2 * dr), height: K.px(2 * dr), borderRadius: '999px',
      background: 'var(--ink)', border: `${Math.max(3, dr * 0.32)}px solid #fff` }, '', G);
    const P = K.el('pill', { left: K.px(X(o.pill[0])), top: K.px(Y(o.pill[2])), height: K.px(ph), fontSize: K.px(ph * 0.47),
      background: `var(--${o.bg || 'white'})`, color: 'var(--ink)', transformOrigin: 'left center' }, o.html, G);
    const draw = t => {
      const t0 = o.t0 || 0;
      const pd = K.seg(t, t0, t0 + 0.25); dot.style.opacity = K.clamp(pd * 3); dot.style.transform = `scale(${K.outBack(pd)})`;
      svg.querySelector('path').style.strokeDashoffset = 1 - K.outCubic(K.seg(t, t0 + 0.15, t0 + 0.55));
      const pp = K.seg(t, t0 + 0.45, t0 + 0.85); P.style.opacity = K.clamp(pp * 3); P.style.transform = `scale(${0.6 + 0.4 * K.outBack(pp)})`;
    };
    draw(-1);
    return { draw };
  };

  // ---- ground: paper with light grain and one soft accent cone from the bottom left
  K.ground = (parent, W, H, o = {}) => {
    const g = K.el('a', { left: '0', top: '0', width: K.px(W), height: K.px(H), background: 'var(--paper)', overflow: 'hidden' }, '', parent);
    if (o.cone !== false) K.el('a', { left: K.px(-W * 0.35), bottom: K.px(-H * 0.55), width: K.px(W * 1.1), height: K.px(H * 1.1), borderRadius: '50%',
      background: 'radial-gradient(closest-side, color-mix(in srgb, var(--accent) 70%, transparent) 0%, transparent 100%)', opacity: o.coneOpacity ?? 0.55 }, '', g);
    if (o.field) K.el('a', { right: K.px(-W * 0.3), top: K.px(-H * 0.35), width: K.px(W * 0.9), height: K.px(H * 0.9), borderRadius: '50%',
      background: 'radial-gradient(closest-side, color-mix(in srgb, var(--accent-2) 60%, transparent) 0%, transparent 100%)', opacity: 0.5 }, '', g);
    const c = document.createElement('canvas'); c.width = 256; c.height = 256; const x = c.getContext('2d'), im = x.createImageData(256, 256), r = K.rng(99);
    for (let i = 0; i < im.data.length; i += 4) { const v = 110 + r() * 145; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 22; }
    x.putImageData(im, 0, 0);
    K.el('a', { left: '0', top: '0', width: '100%', height: '100%', backgroundImage: `url(${c.toDataURL()})`, mixBlendMode: 'multiply', opacity: 0.6 }, '', g);
    return g;
  };

  // ---- UI card: white, rounded, light border, soft shadow, header row with icon, title and grey chip
  K.uiCard = (parent, x, y, w, h, o = {}) => {
    const fs = o.fs || 26;
    const C = K.el('card', { left: K.px(x), top: K.px(y), width: K.px(w), height: K.px(h) }, '', parent);
    if (o.header) {
      const hd = K.el('a', { left: K.px(fs * 0.9), top: K.px(fs * 0.7), right: K.px(fs * 0.9), height: K.px(fs * 1.6), display: 'flex', alignItems: 'center',
        gap: K.px(fs * 0.45), fontSize: K.px(fs), whiteSpace: 'nowrap' }, (o.icon ? K.I[o.icon] : '') + `<span>${o.header}</span>`, C);
      if (o.chip) K.el('a', { position: 'static', marginLeft: 'auto', display: 'inline-flex', alignItems: 'center', height: K.px(fs * 1.25), padding: `0 ${fs * 0.55}px`,
        borderRadius: '999px', background: 'var(--paper)', color: 'var(--muted)', fontSize: K.px(fs * 0.72) }, o.chip, hd);
    }
    return C;
  };

  // shared CSS for every scene
  const st = document.createElement('style');
  st.textContent = `* { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { overflow: hidden; background: var(--paper); font-family: var(--f-sans); font-weight: 500; color: var(--ink); -webkit-font-smoothing: antialiased; }
  b { font-weight: 700; } i { font-style: italic; }
  .a { position: absolute; }
  .pill { position: absolute; display: flex; align-items: center; justify-content: center; gap: .4em; border-radius: 999px; padding: 0 .9em; white-space: nowrap; }
  .card { position: absolute; background: var(--white); border: 2px solid var(--line); border-radius: 18px; box-shadow: 0 18px 40px -22px rgba(0,0,0,.35); }
  .vid { position: absolute; overflow: hidden; background: #000; border-radius: 14px; }
  .vid img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
  .lane { position: absolute; display: flex; align-items: center; border-radius: 999px; overflow: hidden; }
  .ll { display: flex; align-items: center; gap: .4em; flex: none; white-space: nowrap; }
  .tr { position: relative; flex: 1; display: flex; align-items: center; height: 100%; overflow: hidden; }
  .tr i { display: block; border-radius: 999px; flex: none; }
  .chip { position: absolute; top: 50%; display: flex; align-items: center; gap: .35em; border-radius: 999px; padding: 0 .7em; white-space: nowrap; }
  svg.i { width: .95em; height: .95em; flex: none; }`;
  document.head.appendChild(st);
  window.K = K;
})();
