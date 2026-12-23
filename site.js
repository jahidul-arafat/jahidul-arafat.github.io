// Adds switching, filtering, stepping and tooltips to the figures. Pages stay readable without it.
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

// Menu on small screens
const menu = document.querySelector('.menu');
menu.onclick = () => menu.setAttribute('aria-expanded', menu.getAttribute('aria-expanded') !== 'true');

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

// One panel at a time
document.querySelectorAll('[data-tabs]').forEach(box => {
  const panels = [...box.querySelectorAll('.panel')];
  const [row, choose] = picker(box.dataset.tabs, panels.map(p => p.dataset.name), i => panels.forEach((p, k) => { p.hidden = k !== i; }));
  box.prepend(row);
  choose(0);
});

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
  choose(0);
});

// Numbered steps with one note at a time
document.querySelectorAll('[data-steps]').forEach(box => {
  const buttons = [...box.querySelectorAll('button')], notes = [...box.querySelectorAll('.notes li')];
  const show = i => { buttons.forEach((b, k) => b.setAttribute('aria-pressed', k === i)); notes.forEach((n, k) => { n.hidden = k !== i; }); };
  buttons.forEach((b, i) => { b.onclick = () => show(i); });
  box.querySelector('.notes').setAttribute('aria-live', 'polite');
  show(0);
});

// Follow a request through an architecture diagram
document.querySelectorAll('[data-walk]').forEach(box => {
  const layers = [...box.querySelectorAll('.layer')], flows = [...box.querySelectorAll('.flow')];
  let at = -1;
  const row = make('div', 'pick'), next = make('button', '', 'Follow a request'), all = make('button', '', 'Show all');
  next.type = all.type = 'button';
  const show = i => {
    at = i;
    box.classList.toggle('walking', i >= 0);
    layers.forEach((l, k) => l.classList.toggle('now', k === i));
    flows.forEach((f, k) => f.classList.toggle('now', k === i - 1));
    all.hidden = i < 0;
    next.textContent = i < 0 ? 'Follow a request' : i < layers.length - 1 ? `Next step (${i + 1} of ${layers.length})` : 'Start again';
  };
  next.onclick = () => show(at < layers.length - 1 ? at + 1 : 0);
  all.onclick = () => show(-1);
  row.append(next, all);
  box.before(row);
  show(-1);
});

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
