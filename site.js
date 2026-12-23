// Shows one topic at a time, chosen from the drop-down in its title, and puts the figures in motion. Pages stay readable without it.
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

// Green look, or white; the choice stays on this device
const look = document.querySelector('.look'), root = document.documentElement;
const label = () => {
  const other = root.dataset.look === 'white' ? 'Green' : 'White';
  look.textContent = other;
  look.setAttribute('aria-label', `${other}: switch to the ${other.toLowerCase()} look`);
};
look.onclick = () => {
  if (root.dataset.look === 'white') delete root.dataset.look; else root.dataset.look = 'white';
  try { localStorage.setItem('look', root.dataset.look || 'green'); } catch {}
  label();
};
label();

const still = matchMedia('(prefers-reduced-motion:reduce)').matches;
const $$ = (sel, el = document) => [...el.querySelectorAll(sel)];

// ---- Figures that play ----
// Runs a list of steps with captions. The figure plays only while it can be seen.
const player = (box, names, show) => {
  const says = $$('.says > li', box), n = says.length, ctl = make('div', 'ctl');
  const play = make('button', 'play', 'Pause');
  play.type = 'button';
  let at = 0, timer = 0, on = !still, seen = false;
  const nums = names.map((name, i) => {
    const b = make('button', '', name);
    b.type = 'button';
    if (name === String(i + 1)) b.setAttribute('aria-label', `Step ${i + 1}`);
    b.onclick = () => { on = false; go(i); };
    return b;
  });
  const go = i => {
    clearTimeout(timer);
    at = i;
    says.forEach((s, k) => s.classList.toggle('on', k === i));
    nums.forEach((b, k) => b.setAttribute('aria-pressed', k === i));
    play.textContent = on ? 'Pause' : 'Play';
    show(i);
    if (on && seen) timer = setTimeout(() => go((at + 1) % n), 1900 + says[i].textContent.length * 38);
  };
  play.onclick = () => { on = !on; go(on ? (at + 1) % n : at); };
  ctl.append(play, ...nums);
  box.prepend(ctl);
  go(0);
  new IntersectionObserver(e => {
    seen = e[0].isIntersecting;
    if (seen) go(at); else clearTimeout(timer);
  }).observe(box);
};

const NS = 'http://www.w3.org/2000/svg';
const svg = (tag, cls) => { const e = document.createElementNS(NS, tag); if (cls) e.setAttribute('class', cls); return e; };

$$('[data-flow]').forEach(box => {
  const area = box.querySelector('.lanes'), nodes = {}, wires = svg('svg', 'wires'), paths = {};
  wires.setAttribute('aria-hidden', 'true');
  area.prepend(wires);
  $$('.node', area).forEach(n => { nodes[n.dataset.n] = n; });
  const steps = $$('.says > li', box).map(li => ({
    tone: li.dataset.tone || '',
    moves: li.dataset.go.split(' ').map(m => { const [a, b] = m.split(/[>!]/); return { a, b, stop: m.includes('!') }; }),
  }));
  steps.forEach(s => s.moves.forEach(({ a, b }) => {
    if (!b || paths[`${a}>${b}`]) return;
    wires.append(paths[`${a}>${b}`] = svg('path'));
  }));
  // A line leaves one box and enters the other on the sides that face each other
  const draw = () => {
    const o = area.getBoundingClientRect();
    const at = id => { const r = nodes[id].getBoundingClientRect(); return { l: r.left - o.left, r: r.right - o.left, t: r.top - o.top, b: r.bottom - o.top, x: r.left - o.left + r.width / 2, y: r.top - o.top + r.height / 2 }; };
    for (const key in paths) {
      const [a, b] = key.split('>').map(at);
      let d;
      if (a.r < b.l || b.r < a.l) {
        if (Math.min(a.b, b.b) < Math.max(a.t, b.t) && matchMedia('(max-width:760px)').matches) d = vertical(a, b); else {
          const right = a.r < b.l, x1 = right ? a.r : a.l, x2 = right ? b.l : b.r, m = (x1 + x2) / 2, s = right ? -5 : 5;
          d = `M${x1} ${a.y + s}C${m} ${a.y + s} ${m} ${b.y + s} ${x2} ${b.y + s}`;
        }
      } else d = vertical(a, b);
      paths[key].setAttribute('d', d);
    }
  };
  const vertical = (a, b) => {
    const down = a.b <= b.t, y1 = down ? a.b : a.t, y2 = down ? b.t : b.b, m = (y1 + y2) / 2, s = down ? -5 : 5;
    return `M${a.x + s} ${y1}C${a.x + s} ${m} ${b.x + s} ${m} ${b.x + s} ${y2}`;
  };
  let frame = 0;
  const clear = () => {
    cancelAnimationFrame(frame);
    $$('circle,.stop', wires).forEach(e => e.remove());
    $$('.go', wires).forEach(e => e.classList.remove('go'));
    Object.values(nodes).forEach(n => n.classList.remove('from', 'hit', 'bad', 'ok'));
  };
  const end = ({ b, stop }, tone) => {
    if (!stop && b) nodes[b].classList.add('hit', ...(tone ? [tone] : []));
  };
  const cross = p => {
    const q = p.getPointAtLength(p.getTotalLength() * .5), x = svg('path', 'stop');
    x.setAttribute('d', `M${q.x - 8} ${q.y - 8}l16 16M${q.x + 8} ${q.y - 8}l-16 16`);
    wires.append(x);
  };
  const show = i => {
    clear();
    if (!area.offsetWidth) return;
    draw();
    const { tone, moves } = steps[i];
    // Moves that start where an earlier one ended wait for it
    const wave = [], reach = {};
    moves.forEach((m, k) => { wave[k] = reach[m.a] === undefined ? 0 : reach[m.a] + 1; if (m.b) reach[m.b] = Math.max(reach[m.b] ?? 0, wave[k]); });
    const run = moves.map((m, k) => {
      if (!m.b) { nodes[m.a].classList.add('hit'); return null; }
      const path = paths[`${m.a}>${m.b}`], lane = nodes[m.a].closest('.lane');
      const color = tone === 'bad' || m.stop ? 'var(--attack)' : tone === 'ok' ? 'var(--data)' : getComputedStyle(lane).getPropertyValue('--k');
      path.style.setProperty('--c', color);
      if (still) { path.classList.add('go'); end(m, tone); if (m.stop) cross(path); return null; }
      const dots = [0, 1, 2, 3].map(() => { const c = svg('circle'); c.setAttribute('r', 5); c.style.setProperty('--c', color); c.style.opacity = 0; wires.append(c); return c; });
      return { m, path, dots, len: path.getTotalLength(), wait: wave[k] * 850, begun: false, done: false };
    }).filter(Boolean);
    const t0 = performance.now();
    const tick = now => {
      let live = false;
      run.forEach(r => {
        const t = now - t0 - r.wait, far = r.m.stop ? .5 : 1;
        if (t < 0) { live = true; return; }
        if (!r.begun) { r.begun = true; nodes[r.m.a].classList.add('from'); r.path.classList.add('go'); }
        r.dots.forEach((c, k) => {
          const u = (t - k * 150) / 800;
          c.style.opacity = u > 0 && u < 1 ? 1 : 0;
          if (u > 0 && u < 1) { live = true; const q = r.path.getPointAtLength(r.len * far * (u < .5 ? 2 * u * u : 1 - 2 * (1 - u) ** 2)); c.setAttribute('cx', q.x); c.setAttribute('cy', q.y); }
        });
        if (t < 800) live = true;
        else if (!r.done) { r.done = true; end(r.m, tone); if (r.m.stop) cross(r.path); }
      });
      if (live) frame = requestAnimationFrame(tick);
    };
    frame = requestAnimationFrame(tick);
  };
  let last = 0;
  player(box, steps.map((_, i) => String(i + 1)), i => { last = i; show(i); });
  new ResizeObserver(() => { if (area.offsetWidth) { draw(); } }).observe(area);
});

$$('.llm').forEach(box => {
  const views = $$('.view', box), toks = $$('.tok', box), arcs = box.querySelector('.arcs');
  player(box, box.dataset.play.split('|'), i => {
    box.className = `llm s${i}`;
    views.forEach((v, k) => v.classList.toggle('on', k === i));
    toks.forEach((t, k) => t.classList.toggle('look', i === 1 && [1, 3, 5].includes(k)));
    arcs.replaceChildren();
    if (i !== 1 || !box.offsetWidth) return;
    const o = arcs.getBoundingClientRect(), mid = k => { const r = toks[k].getBoundingClientRect(); return [r.left + r.width / 2 - o.left, r.bottom - o.top]; };
    [[1, 7], [3, 4], [0, 1.5], [4, 1.5]].forEach(([k, w]) => {
      const [x1, y1] = mid(5), [x2, y2] = mid(k), p = svg('path'), h = 20 + Math.min(80, Math.abs(x1 - x2) * .28);
      p.setAttribute('d', `M${x1} ${y1}C${x1} ${y1 + h} ${x2} ${y2 + h} ${x2} ${y2}`);
      p.setAttribute('pathLength', 1);
      p.style.strokeWidth = w;
      arcs.append(p);
    });
  });
});

// One panel at a time
$$('[data-tabs]').forEach(box => {
  const panels = $$(':scope > .panel', box);
  const [row, choose] = picker(box.dataset.tabs, panels.map(p => p.dataset.name), i => panels.forEach((p, k) => { p.hidden = k !== i; }));
  box.prepend(row);
  choose(0);
});

// On phones, long list items show two lines until they are tapped
$$('.stage ul:not([class]) > li').forEach(li => li.addEventListener('click', e => { if (!e.target.closest('a')) li.classList.toggle('all'); }));

// Filter by area
document.querySelectorAll('[data-filter]').forEach(box => {
  const names = box.dataset.filter.split('|');
  const items = [...box.querySelectorAll('[data-areas]')];
  const [row, choose] = picker('Filter', ['All', ...names], i => {
    items.forEach(el => { el.hidden = i > 0 && !el.dataset.areas.split(', ').includes(names[i - 1]); });
    box.classList.toggle('sel', i > 0);
    box.querySelectorAll('summary').forEach(s => s.querySelectorAll(':scope > span').forEach((d, k) => d.classList.toggle('sel', k === i - 1)));
  });
  box.before(row);
  choose(+box.dataset.first || 0);
});

// ---- One topic on each screen ----
const topics = $$('.topic'), page = document.body.dataset;
const link = (cls, href, text) => { const a = make('a', cls, text); a.href = href; return a; };
const opener = (button, holder) => {
  const set = open => { button.setAttribute('aria-expanded', open); holder.classList.toggle('open', open); const m = holder.querySelector('.menu'); if (m) m.hidden = !open; if (open) holder.querySelector('[aria-current]')?.scrollIntoView({ block: 'nearest' }); };
  button.onclick = () => set(button.getAttribute('aria-expanded') !== 'true');
  holder.addEventListener('keydown', e => {
    const items = $$('a', holder.querySelector('.menu, #nav')), i = items.indexOf(document.activeElement);
    if (e.key === 'Escape') { set(false); button.focus(); }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      if (button.getAttribute('aria-expanded') !== 'true') set(true);
      items[(i + (e.key === 'ArrowDown' ? 1 : items.length - 1) + (i < 0 && e.key === 'ArrowUp' ? 1 : 0)) % items.length].focus();
    }
  });
  document.addEventListener('click', e => { if (!holder.contains(e.target) || e.target.closest('.menu a')) set(false); });
  return set;
};
const areas = document.querySelector('.areas');
opener(areas.querySelector('.area'), areas);

// The title of each topic is the drop-down
topics.forEach(topic => {
  const h = topic.querySelector('h2');
  if (!h || topics.length < 2) return;
  const button = make('button', 'now'), menu = make('nav', 'menu'), holder = make('div', 'areas');
  button.type = 'button';
  button.setAttribute('aria-expanded', 'false');
  button.append(...h.childNodes);
  menu.hidden = true;
  menu.setAttribute('aria-label', 'Topics');
  topics.forEach(x => { const a = link('', `#${x.id}`, x.dataset.menu); if (x === topic) a.setAttribute('aria-current', 'true'); menu.append(a); });
  h.append(button);
  h.before(holder);
  holder.append(h, menu);
  opener(button, holder);
});

// On the first screen, a large drop-down leads to every area
const start = document.querySelector('.start');
if (start) {
  const holder = make('div', 'areas'), button = make('button', 'area', 'Show me\u2026'), menu = make('nav', 'menu');
  button.type = 'button';
  button.setAttribute('aria-expanded', 'false');
  menu.setAttribute('aria-label', 'What to see');
  menu.hidden = true;
  [['#value', 'What I add to AI'], ['projects.html', 'What changed with AI at work'], ['research.html#race', 'The AI arms race'], ['research.html#inside', 'Inside a language model'], ['architecture.html', 'Nine architectures in motion'], ['experience.html', 'My jobs since 2011'], ['about.html#contact', 'How to reach me']]
    .forEach(([h, t]) => menu.append(link('', h, t)));
  holder.append(button, menu);
  start.append(holder);
  opener(button, holder);
}

const bar = make('nav', 'bar'), row = make('div', 'wrap'), prev = link('pn', '#'), next = link('pn next', '#'), ticks = make('div', 'ticks'), count = make('span', 'count');
bar.setAttribute('aria-label', 'Previous and next');
topics.forEach(x => { const a = link('', `#${x.id}`); a.title = x.dataset.menu; a.setAttribute('aria-label', x.dataset.menu); ticks.append(a); });
const middle = make('div');
middle.append(ticks, count);
row.append(prev, middle, next);
bar.append(row);
document.body.append(bar);
const [beforeUrl, beforeName] = (page.before || '').split('|'), [afterUrl, afterName] = (page.after || '').split('|');
const aim = (a, url, name, words) => {
  a.style.visibility = url ? '' : 'hidden';
  if (!url) return;
  a.href = url;
  a.setAttribute('aria-label', name);
  a.replaceChildren(...words(make('span', 'long', name), name));
};
let current = -1;
const show = () => {
  const target = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
  const i = Math.max(0, topics.indexOf(target && target.closest('.topic')));
  document.documentElement.style.setProperty('--from', i < current ? '-24px' : '24px');
  current = i;
  topics.forEach((x, k) => x.classList.toggle('on', k === i));
  $$('a', ticks).forEach((a, k) => { if (k === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  count.textContent = `${i + 1} of ${topics.length}`;
  const p = topics[i - 1], n = topics[i + 1];
  aim(prev, p ? `#${p.id}` : beforeUrl, p ? p.dataset.menu : beforeName, long => ['\u2190 ', long]);
  aim(next, n ? `#${n.id}` : afterUrl, n ? n.dataset.menu : afterName, (_, name) => [make('span', '', name), '\u2192']);
  scrollTo(0, 0);
};
addEventListener('hashchange', show);
show();
addEventListener('keydown', e => {
  if (e.target.closest('input,textarea,select,.areas,.scroll') || e.altKey || e.ctrlKey || e.metaKey) return;
  const a = e.key === 'ArrowRight' ? next : e.key === 'ArrowLeft' ? prev : null;
  if (a && a.style.visibility !== 'hidden') a.click();
});

// Behind the name: many agents, one mind that directs them
const canvas = document.querySelector('.hero canvas');
if (canvas) {
  const c = canvas.getContext('2d'), kinds = ['--ai', '--system', '--data', '--person', '--attack'];
  const agents = Array.from({ length: 16 }, (_, i) => ({ a: i * 2.4, r: .45 + (i * 37 % 55) / 100, k: kinds[i % 5], v: (.05 + (i % 4) * .02) * (i % 2 ? 1 : -1), p: i / 16 }));
  let w = 0, h = 0, colors = {};
  const size = () => { const d = Math.min(devicePixelRatio, 2); w = canvas.offsetWidth; h = canvas.offsetHeight; canvas.width = w * d; canvas.height = h * d; c.setTransform(d, 0, 0, d, 0, 0); };
  const paint = time => {
    const s = time / 1000, small = w < 760, x = w * (small ? .72 : .76), y = h * (small ? .13 : .38), R = Math.min(w * (small ? .36 : .24), h * .36);
    c.clearRect(0, 0, w, h);
    c.globalAlpha = small ? .3 : .75;
    agents.forEach(g => {
      const a = g.a + s * g.v, gx = x + Math.cos(a) * R * g.r * 1.25, gy = y + Math.sin(a) * R * g.r, u = (s * .32 + g.p) % 1, back = u > .5, q = back ? 2 - 2 * u : 2 * u;
      c.strokeStyle = colors['--rest'];
      c.lineWidth = 1;
      c.beginPath(); c.moveTo(x, y); c.lineTo(gx, gy); c.stroke();
      c.fillStyle = colors[g.k];
      c.beginPath(); c.arc(gx, gy, 7, 0, 7); c.fill();
      c.fillStyle = back ? colors['--data'] : colors['--person'];
      c.beginPath(); c.arc(x + (gx - x) * q, y + (gy - y) * q, 3, 0, 7); c.fill();
    });
    c.fillStyle = colors['--person'];
    c.beginPath(); c.arc(x, y, 15 + Math.sin(s * 2) * 1.5, 0, 7); c.fill();
    c.globalAlpha = 1;
  };
  const tint = () => { const st = getComputedStyle(root); [...kinds, '--rest'].forEach(k => { colors[k] = st.getPropertyValue(k).trim(); }); };
  tint();
  look.addEventListener('click', () => { tint(); if (still) paint(9000); });
  new ResizeObserver(() => { if (canvas.offsetWidth) { size(); paint(9000); } }).observe(canvas);
  const loop = time => { if (canvas.offsetWidth) paint(time); requestAnimationFrame(loop); };
  if (!still) requestAnimationFrame(loop);
}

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
