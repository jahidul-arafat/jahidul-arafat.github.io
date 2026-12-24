// Shows one topic at a time, chosen from the list, and marks a path in a figure when a step is chosen. Pages stay readable without it.
document.documentElement.classList.add('js');
const make = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };
const picker = (label, names, onPick) => {
  const row = make('div', 'pick');
  row.setAttribute('role', 'group');
  row.setAttribute('aria-label', label);
  const buttons = names.map((name, i) => {
    const b = make('button', '', name);
    b.type = 'button';
    b.onclick = () => choose(i);
    row.append(b);
    return b;
  });
  const choose = i => { buttons.forEach((b, k) => b.setAttribute('aria-pressed', k === i)); onPick(i); };
  return [row, choose];
};

// Light, or the dark green look. The choice stays in this browser.
const root = document.documentElement, look = document.querySelector('.look');
const showLook = () => { look.textContent = root.dataset.look === 'dark' ? 'Light theme' : 'Dark theme'; };
look.hidden = false;
look.onclick = () => {
  if (root.dataset.look === 'dark') delete root.dataset.look; else root.dataset.look = 'dark';
  try { localStorage.setItem('look', root.dataset.look || 'light'); } catch {}
  showLook();
};
showLook();

const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];
const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const phone = matchMedia('(max-width:1199px)');

// ---- Architecture figures ----
const NS = 'http://www.w3.org/2000/svg';
const svg = (tag, attrs = {}) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; };
$$('[data-flow]').forEach((box, n) => {
  const area = box.querySelector('.lanes'), nodes = {}, paths = {}, wires = svg('svg', { class: 'wires', 'aria-hidden': 'true' });
  const defs = svg('defs'), marker = svg('marker', { id: `tip${n}`, viewBox: '0 0 8 8', refX: 7, refY: 4, markerWidth: 7, markerHeight: 7, orient: 'auto', markerUnits: 'userSpaceOnUse' });
  marker.append(svg('path', { d: 'M1 1L7 4L1 7', style: 'stroke:context-stroke;stroke-width:1.3' }));
  defs.append(marker);
  wires.append(defs);
  area.prepend(wires);
  $$('.node', area).forEach(e => { nodes[e.dataset.n] = e; });
  const items = $$('.steps li', box);
  const steps = items.map(li => ({
    tone: li.dataset.tone || '',
    moves: li.dataset.go.split(' ').map(m => { const [a, b] = m.split(/[>!]/); return { a, b, stop: m.includes('!') }; }),
  }));
  steps.forEach(s => s.moves.forEach(({ a, b }) => {
    if (b && !paths[`${a}>${b}`]) wires.append(paths[`${a}>${b}`] = svg('path', { 'marker-end': `url(#tip${n})` }));
  }));
  // A line leaves one box and enters the other on the sides that face each other
  const draw = () => {
    const o = area.getBoundingClientRect();
    const at = id => { const r = nodes[id].getBoundingClientRect(); return { l: r.left - o.left, r: r.right - o.left, t: r.top - o.top, b: r.bottom - o.top, x: r.left - o.left + r.width / 2, y: r.top - o.top + r.height / 2 }; };
    for (const key in paths) {
      const [from, to] = key.split('>'), a = at(from), b = at(to), both = paths[`${to}>${from}`], apart = a.r < b.l || b.r < a.l;
      if (apart && !(phone.matches && (a.b <= b.t || b.b <= a.t))) {
        const right = a.r < b.l, x1 = right ? a.r : a.l, x2 = right ? b.l : b.r, m = (x1 + x2) / 2, s = both ? (right ? -5 : 5) : 0;
        paths[key].setAttribute('d', `M${x1} ${a.y + s}C${m} ${a.y + s} ${m} ${b.y + s} ${x2} ${b.y + s}`);
      } else {
        const down = a.b <= b.t, y1 = down ? a.b : a.t, y2 = down ? b.t : b.b, m = (y1 + y2) / 2, s = both ? (down ? -5 : 5) : 0;
        paths[key].setAttribute('d', `M${a.x + s} ${y1}C${a.x + s} ${m} ${b.x + s} ${m} ${b.x + s} ${y2}`);
      }
    }
  };
  let chosen = -1, timer = 0, frame = 0;
  const buttons = items.map((li, i) => {
    const b = make('button');
    b.type = 'button';
    b.append(...li.childNodes);
    li.append(b);
    b.onclick = () => { stop(); mark(chosen === i ? -1 : i); };
    return b;
  });
  const mark = i => {
    chosen = i;
    cancelAnimationFrame(frame);
    $$('circle,.stop', wires).forEach(e => e.remove());
    $$('.go', wires).forEach(e => e.classList.remove('go'));
    Object.values(nodes).forEach(e => e.classList.remove('hit'));
    wires.classList.toggle('picked', i >= 0);
    items.forEach((li, k) => { li.classList.toggle('on', k === i); buttons[k].setAttribute('aria-pressed', k === i); });
    if (i < 0) return;
    const { tone, moves } = steps[i];
    moves.forEach(({ a, b, stop: blocked }) => {
      const color = tone === 'bad' || blocked ? 'var(--attack)' : 'var(--acc)';
      [a, blocked ? null : b].forEach(id => { if (id) { nodes[id].classList.add('hit'); nodes[id].style.setProperty('--c', color); } });
      if (!b) return;
      const p = paths[`${a}>${b}`];
      p.style.setProperty('--c', color);
      p.classList.add('go');
      if (blocked) { const q = p.getPointAtLength(p.getTotalLength() / 2); wires.append(svg('path', { class: 'stop', d: `M${q.x - 6} ${q.y - 6}l12 12M${q.x + 6} ${q.y - 6}l-12 12` })); }
    });
  };
  // "Play" goes through the steps once, with one dot on each line
  const play = make('button', '', 'Play');
  play.type = 'button';
  const stop = () => { clearTimeout(timer); timer = 0; play.textContent = 'Play'; };
  const run = i => {
    if (i >= steps.length) { stop(); mark(-1); return; }
    mark(i);
    const lines = still ? [] : steps[i].moves.filter(m => m.b).map(m => ({ p: paths[`${m.a}>${m.b}`], far: m.stop ? .5 : 1, dot: wires.appendChild(svg('circle', { r: 4 })) }));
    const t0 = performance.now();
    const move = now => {
      const u = Math.min(1, (now - t0) / 1100), e = u < .5 ? 2 * u * u : 1 - 2 * (1 - u) ** 2;
      lines.forEach(({ p, far, dot }) => { const q = p.getPointAtLength(p.getTotalLength() * far * e); dot.setAttribute('cx', q.x); dot.setAttribute('cy', q.y); dot.style.setProperty('--c', p.style.getPropertyValue('--c')); });
      if (u < 1) frame = requestAnimationFrame(move); else lines.forEach(l => l.dot.remove());
    };
    if (lines.length) frame = requestAnimationFrame(move);
    timer = setTimeout(() => run(area.offsetWidth ? i + 1 : steps.length), 1800 + items[i].textContent.length * 38);
  };
  play.onclick = () => { if (timer) stop(); else { play.textContent = 'Stop'; run(chosen < 0 ? 0 : chosen); } };
  box.querySelector('.steps h2').append(play);
  new ResizeObserver(() => { if (area.offsetWidth) { draw(); if (!timer) mark(chosen); } }).observe(area);
});

// One panel at a time
$$('[data-tabs]').forEach(box => {
  const panels = $$(':scope > .panel', box);
  const [row, choose] = picker(box.dataset.tabs, panels.map(p => p.dataset.name), i => panels.forEach((p, k) => { p.hidden = k !== i; }));
  box.prepend(row);
  choose(0);
});

// ---- One topic at a time ----
const list = document.querySelector('.list');
if (list) {
  const topics = $$('.topic'), links = $$('a', list), names = links.map(a => a.firstChild.textContent);
  const label = make('label', 'choose', 'Topic'), select = make('select');
  names.forEach((name, i) => { const o = make('option', '', name); o.value = topics[i].id; select.append(o); });
  select.onchange = () => { location.hash = select.value; };
  label.append(select);
  list.before(label);
  topics.forEach((x, i) => {
    if (i + 1 === topics.length) return;
    const p = make('p', 'after', 'Next: '), a = make('a', '', names[i + 1]);
    a.href = `#${topics[i + 1].id}`;
    p.append(a);
    x.append(p);
  });
  // Addresses from earlier versions of the site
  const moved = { cities: 'city', map: 'impact', results: 'stores', fraud: 'payments', quantization: 'inside', honest: 'codecite', questions: 'advising.html#useful', approach: 'advising.html#approach', contact: 'advising.html#contact', codecite: 'research.html#codecite', code: 'research.html#code' };
  const show = () => {
    if (location.hash === '#main') return;
    let id = '';
    try { id = decodeURIComponent(location.hash.slice(1)); } catch {}
    if (id && !document.getElementById(id) && moved[id]) { location.replace(moved[id].includes('#') ? moved[id] : `#${moved[id]}`); return; }
    const target = id && document.getElementById(id);
    const i = Math.max(0, topics.indexOf(target && target.closest('.topic')));
    topics.forEach((x, k) => x.classList.toggle('on', k === i));
    links.forEach((a, k) => { if (k === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    select.selectedIndex = i;
    document.title = `${names[i]} | Jahidul Arafat`;
    scrollTo(0, 0);
  };
  addEventListener('hashchange', show);
  topics[0].classList.add('on');
  show();
}

// Certificates open over the page, full screen. Without this script the link opens the picture itself.
$$('a[href$=".jpg"]').forEach(link => link.addEventListener('click', e => {
  if (e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault();
  const box = make('dialog', 'full'), img = make('img'), close = make('button', '', 'Close');
  img.src = link.href;
  img.alt = 'Certificate: Presidential Graduate Research Fellowship, Auburn University, 2024-2025, awarded to Jahidul Arafat';
  box.setAttribute('aria-label', 'Certificate');
  close.type = 'button';
  box.append(close, img);
  box.onclick = () => box.close();
  box.onclose = () => { box.remove(); link.focus(); };
  document.body.append(box);
  box.showModal();
}));

// Tooltip for every mark, by pointer, touch or keyboard
const tip = make('div');
tip.id = 'tip';
tip.hidden = true;
document.body.append(tip);
const place = el => {
  tip.replaceChildren(make('b', '', el.dataset.v), document.createTextNode(el.dataset.l));
  tip.hidden = false;
  const mark = el.querySelector('.bt, .db') || el, r = mark.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight;
  tip.style.left = Math.max(8, Math.min(innerWidth - w - 8, r.left + r.width / 2 - w / 2)) + 'px';
  tip.style.top = (r.top - h - 8 > 0 ? r.top - h - 8 : r.bottom + 8) + 'px';
};
const hide = () => { tip.hidden = true; };
document.querySelectorAll('[data-v]').forEach(el => {
  el.addEventListener('pointerenter', () => place(el));
  el.addEventListener('focus', () => place(el));
  el.addEventListener('pointerleave', hide);
  el.addEventListener('blur', hide);
});
addEventListener('scroll', hide, { passive: true });

// On paper every closed part is open, and the figure lines are drawn for the width of the page
let closed = [];
addEventListener('beforeprint', () => { closed = $$('details:not([open])'); closed.forEach(d => { d.removeAttribute('name'); d.open = true; }); });
addEventListener('afterprint', () => { closed.forEach(d => { d.open = false; }); });
