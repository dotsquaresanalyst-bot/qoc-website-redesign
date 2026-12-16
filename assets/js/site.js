{
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const header = document.querySelector('.site-header');
  const hwrap = header && header.querySelector('.wrap');
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('site-nav');

  /* ---------- Header: collapse the menu whenever the full row does not fit ---------- */
  function fitHeader() {
    if (!header) return;
    header.classList.remove('compact');
    if (innerWidth <= 760 || hwrap.scrollWidth > hwrap.clientWidth + 1) header.classList.add('compact');
    if (!header.classList.contains('compact') && nav) { nav.classList.remove('open'); btn && btn.setAttribute('aria-expanded', 'false'); }
  }
  fitHeader();
  addEventListener('resize', fitHeader);
  document.fonts && document.fonts.ready.then(fitHeader);

  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); btn.focus();
      }
    });
  }
  const onScrollHeader = () => header && header.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScrollHeader, { passive: true });
  onScrollHeader();

  /* Current page in the nav */
  const here = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav a').forEach(a => { if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page'); });

  /* ---------- Course ladder (US standard course colours; lengths from QOC's first-event guide) ---------- */
  const ladder = document.getElementById('ladder');
  if (ladder) {
    const courses = [
      ['White', '--c-white', 'Absolute beginners', 2, 3],
      ['Yellow', '--c-yellow', 'Advanced beginners', 2, 3.5],
      ['Orange', '--c-orange', 'Intermediate', 3.5, 4.5],
      ['Brown', '--c-brown', 'Short advanced', 3.5, 4.5],
      ['Green', '--c-green', 'Advanced', 4.5, 5.5],
      ['Red', '--c-red', 'Long advanced', 6, 8],
      ['Blue', '--c-blue', 'Longest advanced', 8, 10]
    ];
    ladder.innerHTML = courses.map(([n, c, lv, a, b], k) =>
      `<li style="--k:${k}"><span class="sw" style="background:var(${c})" aria-hidden="true"></span>` +
      `<span class="nm">${n}<span class="lv">${lv}</span></span>` +
      `<span class="bar" aria-hidden="true"><i style="--a:${a * 10}%;--b:${b * 10}%"></i></span>` +
      `<span class="km tabnum">${a}–${b} km</span></li>`).join('');
  }
  document.querySelectorAll('.steps li').forEach((li, k) => li.style.setProperty('--k', k));

  /* ---------- In-view triggers (chart, steps, closing map) ---------- */
  const targets = document.querySelectorAll('.ladder, .steps, .close-card, .skill');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.target.classList.contains('close-card')) e.target.classList.toggle('in', e.isIntersecting);
      else if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { threshold: 0.35 });
    targets.forEach(t => io.observe(t));
  } else targets.forEach(t => t.classList.add('in'));

  /* ---------- Control-description sheet: highlight the section you're on, fill the course line ---------- */
  const sheetNav = document.querySelector('.sheet');
  if (sheetNav) {
    const links = [...sheetNav.querySelectorAll('a')];
    const secs = links.map(a => document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
    const prog = sheetNav.querySelector('.prog');
    const update = () => {
      const y = innerHeight * .35;
      let cur = 0;
      secs.forEach((s, i) => { if (s.getBoundingClientRect().top <= y) cur = i; });
      links.forEach((a, i) => { a.classList.toggle('on', i <= cur); a.toggleAttribute('aria-current', i === cur); });
      if (prog) prog.style.setProperty('--p', secs.length > 1 ? cur / (secs.length - 1) : 0);
    };
    let tick = false;
    addEventListener('scroll', () => { if (!tick) { tick = true; requestAnimationFrame(() => { update(); tick = false; }); } }, { passive: true });
    update();
  }

  /* ---------- Events filter ---------- */
  const evList = document.getElementById('ev-list');
  if (evList) {
    const chips = [...document.querySelectorAll('.filters .chip')];
    const rows = [...evList.querySelectorAll('.ev')];
    const count = document.getElementById('ev-count');
    chips.forEach(c => c.addEventListener('click', () => {
      chips.forEach(x => x.setAttribute('aria-pressed', String(x === c)));
      const f = c.dataset.f; let n = 0;
      rows.forEach(r => {
        const show = f === 'all' || r.dataset.state === f || r.dataset.kind === f;
        r.hidden = !show; r.classList.remove('enter');
        if (show) { r.style.setProperty('--k', n); void r.offsetWidth; r.classList.add('enter'); n++; }
      });
      count.textContent = n;
    }));
  }

  /* ---------- Contact form (prototype: validates, sends nothing) ---------- */
  const form = document.getElementById('contact-form');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      let first = null;
      form.querySelectorAll('[required]').forEach(el => {
        const ok = el.type === 'email' ? /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()) : el.value.trim() !== '';
        const field = el.closest('.field'); field.classList.toggle('err', !ok);
        el.setAttribute('aria-invalid', String(!ok));
        const msg = field.querySelector('.msg'); if (msg) { msg.id = msg.id || el.id + '-err'; el.setAttribute('aria-describedby', msg.id); }
        if (!ok && !first) first = el;
      });
      if (first) { first.focus(); return; }
      const done = document.getElementById('form-done');
      done.classList.add('show'); done.focus();
    });
  }

  /* ---------- Hero contours: a seeded height field traced with marching squares ---------- */
  const svgNS = 'http://www.w3.org/2000/svg';
  const contours = document.querySelector('.contours');
  function drawContours() {
    if (!contours) return;
    const W = contours.clientWidth, H = contours.clientHeight;
    if (!W || !H) return;
    let seed = 1967;
    const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const G = 64, grid = [];
    for (let i = 0; i < (G + 1) * (G + 1); i++) grid.push(rnd());
    const fade = t => t * t * (3 - 2 * t);
    const vnoise = (x, y) => {
      const xi = Math.floor(x) % G, yi = Math.floor(y) % G, xf = x - Math.floor(x), yf = y - Math.floor(y);
      const g = (a, b) => grid[((b % G) * (G + 1)) + (a % G)];
      const u = fade(xf), v = fade(yf);
      return (g(xi, yi) * (1 - u) + g(xi + 1, yi) * u) * (1 - v) + (g(xi, yi + 1) * (1 - u) + g(xi + 1, yi + 1) * u) * v;
    };
    const field = (x, y) => vnoise(x / 260, y / 260) * .62 + vnoise(x / 120 + 7, y / 120 + 3) * .28 + vnoise(x / 55 + 11, y / 55 + 5) * .10;
    const cs = W > 900 ? 12 : 10, nx = Math.ceil(W / cs) + 1, ny = Math.ceil(H / cs) + 1;
    const f = new Float32Array(nx * ny);
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) f[j * nx + i] = field(i * cs, j * cs);
    const levels = 22, minor = [], index = [];
    for (let L = 1; L < levels; L++) {
      const t = .18 + (L / levels) * .66, out = L % 5 === 0 ? index : minor;
      for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
        const a = f[j * nx + i], b = f[j * nx + i + 1], c = f[(j + 1) * nx + i + 1], d = f[(j + 1) * nx + i];
        const code = (a > t) | ((b > t) << 1) | ((c > t) << 2) | ((d > t) << 3);
        if (code === 0 || code === 15) continue;
        const x = i * cs, y = j * cs, lerp = (p, q) => (t - p) / (q - p);
        const T = [x + cs * lerp(a, b), y], R = [x + cs, y + cs * lerp(b, c)], B = [x + cs * lerp(d, c), y + cs], Lp = [x, y + cs * lerp(a, d)];
        const segs = {1:[Lp,T],2:[T,R],3:[Lp,R],4:[R,B],5:[Lp,T,R,B],6:[T,B],7:[Lp,B],8:[Lp,B],9:[T,B],10:[T,R,Lp,B],11:[R,B],12:[Lp,R],13:[T,R],14:[Lp,T]}[code];
        for (let s = 0; s < segs.length; s += 2) out.push(`M${segs[s][0].toFixed(1)} ${segs[s][1].toFixed(1)}L${segs[s + 1][0].toFixed(1)} ${segs[s + 1][1].toFixed(1)}`);
      }
    }
    contours.setAttribute('viewBox', `0 0 ${W} ${H}`);
    contours.innerHTML = `<path class="c-minor" d="${minor.join('')}"/><path class="c-index" d="${index.join('')}"/>`;
  }
  drawContours();
  requestAnimationFrame(() => requestAnimationFrame(() => contours && contours.classList.add('on')));
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(drawContours, 200); });

  /* ---------- The page as an orienteering course, drawn as you scroll ---------- */
  const course = document.querySelector('.course');
  const main = document.getElementById('main');
  let pts = [], cum = [], total = 0, leg, marks = [];
  function layoutCourse() {
    if (!course || getComputedStyle(course).display === 'none') return;
    const mr = main.getBoundingClientRect(), top = mr.top + scrollY, left = mr.left;
    const rel = r => ({ x: r.left - left, y: r.top + scrollY - top, w: r.width, h: r.height });
    const rows = [...document.querySelectorAll('[data-control]')].map(h => {
      const row = h.closest('.row'), text = h.closest('.text'), vis = row.querySelector('.text ~ *, .photo, .ladder');
      const t = rel(text.getBoundingClientRect()), v = rel((vis && vis !== text ? vis : text).getBoundingClientRect()), hr = rel(h.getBoundingClientRect());
      const gx = t.x < v.x ? (t.x + t.w + v.x) / 2 : (v.x + v.w + t.x) / 2;
      return { x: gx, y: hr.y + Math.min(hr.h, 52) / 2, n: h.dataset.control };
    });
    if (!rows.length) return;
    const facts = rel(document.querySelector('.facts').getBoundingClientRect());
    const close = rel(document.querySelector('.close-card').getBoundingClientRect());
    const start = { x: rows[0].x, y: facts.y + facts.h + (rows[0].y - facts.y - facts.h) * .42, kind: 'start' };
    const items = [...document.querySelectorAll('.news-item')].map(n => rel(n.getBoundingClientRect()));
    const fx = items.length > 1 && items[1].x > items[0].x ? (items[0].x + items[0].w + items[1].x) / 2 : rows[rows.length - 1].x;
    const finish = { x: fx, y: close.y - 46, kind: 'finish' };
    pts = [start, ...rows.map(r => ({ ...r, kind: 'ctrl' })), finish];
    const W = mr.width, H = main.scrollHeight;
    course.setAttribute('width', W); course.setAttribute('height', H); course.setAttribute('viewBox', `0 0 ${W} ${H}`);
    const rad = p => p.kind === 'start' ? 22 : p.kind === 'finish' ? 24 : 22;
    let d = ''; cum = [0]; total = 0;
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1], dx = b.x - a.x, dy = b.y - a.y, len = Math.hypot(dx, dy), ux = dx / len, uy = dy / len;
      const ax = a.x + ux * rad(a), ay = a.y + uy * rad(a), bx = b.x - ux * rad(b), by = b.y - uy * rad(b);
      d += `M${ax} ${ay}L${bx} ${by}`;
      total += Math.hypot(bx - ax, by - ay); cum.push(total);
      pts[i].legStart = { x: ax, y: ay }; pts[i].legEnd = { x: bx, y: by };
    }
    const tri = p => { const r = 21; return [0, 1, 2].map(k => { const ang = -Math.PI / 2 + k * 2 * Math.PI / 3; return `${(p.x + r * Math.cos(ang)).toFixed(1)},${(p.y + r * Math.sin(ang)).toFixed(1)}`; }).join(' '); };
    course.innerHTML = `<path class="leg" d="${d}"/>` + pts.map((p, i) => {
      if (p.kind === 'start') return `<g class="m"><polygon class="mk mk-fill" points="${tri(p)}"/><polygon class="mk" points="${tri(p)}"/></g>`;
      if (p.kind === 'finish') return `<g class="m"><circle class="mk mk-fill" cx="${p.x}" cy="${p.y}" r="20"/><circle class="mk" cx="${p.x}" cy="${p.y}" r="20"/><circle class="mk" cx="${p.x}" cy="${p.y}" r="13"/></g>`;
      return `<g class="m"><circle class="mk mk-fill" cx="${p.x}" cy="${p.y}" r="18"/><circle class="mk" cx="${p.x}" cy="${p.y}" r="18"/><text x="${p.x + 22}" y="${p.y - 18}">${p.n}</text></g>`;
    }).join('');
    leg = course.querySelector('.leg');
    marks = [...course.querySelectorAll('g.m')];
    leg.style.strokeDasharray = total;
    drawCourse();
  }
  function drawCourse() {
    if (!leg) return;
    if (reduce) { leg.style.strokeDashoffset = 0; marks.forEach(m => m.classList.add('on')); return; }
    const mainTop = main.getBoundingClientRect().top + scrollY;
    const yLine = scrollY + innerHeight * .62 - mainTop;
    let drawn = 0;
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i].legStart, b = pts[i].legEnd, segLen = cum[i + 1] - cum[i];
      if (yLine >= b.y) { drawn = cum[i + 1]; continue; }
      if (yLine > a.y) drawn = cum[i] + segLen * (yLine - a.y) / (b.y - a.y);
      break;
    }
    leg.style.strokeDashoffset = Math.max(0, total - drawn);
    marks.forEach((m, i) => m.classList.toggle('on', pts[i].y <= yLine + 30));
  }
  let ticking = false;
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { drawCourse(); ticking = false; }); } }, { passive: true });
  let ct; addEventListener('resize', () => { clearTimeout(ct); ct = setTimeout(layoutCourse, 150); });
  addEventListener('load', layoutCourse);
  document.fonts && document.fonts.ready.then(layoutCourse);
  layoutCourse();
}
