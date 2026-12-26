// The page is complete without this file. It adds the desk lamp, the letters you can move, the small scenes and the
// reading progress. Every piece checks that it is on the page, because the case studies load this file too.
(() => {
  const root = document.documentElement;
  const $ = (s, from = document) => from.querySelector(s);
  const all = (s, from = document) => [...from.querySelectorAll(s)];
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const fill = (text, values) => text.replace(/\{(\w+)\}/g, (_, k) => values[k]);
  const dark = () => root.dataset.theme === "dark";
  let redraw = () => {};

  const onSight = (el, run, threshold = 0.35) => {
    if (!("IntersectionObserver" in window)) return;
    const io = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) { io.disconnect(); run(); }
    }, { threshold });
    io.observe(el);
  };
  const replay = (el) => { el.classList.remove("play"); void el.offsetWidth; el.classList.add("play"); if (el.matches(".bench")) carry(el); };
  // each value lifts off the receipt and travels to its line in the record
  const carry = (bench) => {
    if (calm) return;
    all(".flying", bench).forEach((f) => f.remove());
    const home = bench.getBoundingClientRect();
    all(".receipt .f", bench).forEach((from, i) => {
      const to = $(`.slip [data-l="${from.dataset.l}"] dd`, bench), a = from.getBoundingClientRect(), b = to.getBoundingClientRect();
      const fly = document.createElement("span"), wait = 1150 + i * 130, time = 720;
      fly.className = "flying"; fly.textContent = from.textContent; fly.setAttribute("aria-hidden", "true");
      fly.style.left = a.left - home.left + "px"; fly.style.top = a.top - home.top + "px";
      bench.append(fly);
      const dx = b.right - a.right, dy = b.top - a.top;
      fly.animate([
        { transform: "none", opacity: 0 }, { transform: "translateY(-10px) scale(1.12)", opacity: 1, offset: 0.18 },
        { transform: `translate(${dx * 0.55}px, ${dy * 0.5 - 46}px) scale(1.12)`, opacity: 1, offset: 0.6 },
        { transform: `translate(${dx}px, ${dy}px)`, opacity: 1 },
      ], { delay: wait, duration: time, easing: "cubic-bezier(.45,.05,.25,1)", fill: "backwards" }).finished.then(() => fly.remove(), () => {});
      to.animate([{ opacity: 0 }, { opacity: 0, offset: 0.99 }, { opacity: 1 }], { duration: wait + time });
    });
  };

  // desk lamp: the dark theme, with a pool of light that follows the pointer
  const lamp = $("#lamp");
  if (lamp) {
    const sync = () => lamp.setAttribute("aria-pressed", String(dark()));
    sync();
    lamp.addEventListener("click", () => {
      const swap = () => {
        root.dataset.theme = dark() ? "light" : "dark";
        try { localStorage.setItem("theme", root.dataset.theme); } catch {}
        sync();
        redraw();
      };
      if (calm || !document.startViewTransition) return swap();
      root.classList.add("lamp-swap");
      document.startViewTransition(swap).finished.finally(() => root.classList.remove("lamp-swap"));
    });
    addEventListener("pointermove", (e) => {
      if (!dark()) return;
      root.style.setProperty("--lx", e.clientX + "px");
      root.style.setProperty("--ly", e.clientY + "px");
    }, { passive: true });
  }

  // reading progress on the case studies
  const top = $(".top");
  if (top && $(".case")) {
    const bar = document.createElement("span");
    bar.className = "progress";
    top.append(bar);
    const move = () => { bar.style.transform = `scaleX(${Math.min(1, scrollY / Math.max(1, root.scrollHeight - innerHeight))})`; };
    addEventListener("scroll", move, { passive: true });
    addEventListener("resize", move);
    move();
  }

  // the name: a scan line reads it once, and after that the pointer is a lens on the letter boxes
  const name = $(".hero h1");
  if (name && !calm) document.fonts.ready.then(() => {
    const text = name.firstChild, view = document.createElement("span"), beam = document.createElement("span");
    view.className = "seen"; beam.className = "beam";
    view.setAttribute("aria-hidden", "true"); beam.setAttribute("aria-hidden", "true");
    const build = () => {
      const base = name.getBoundingClientRect(), style = getComputedStyle(name), pen = document.createElement("canvas").getContext("2d");
      pen.font = `${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
      view.replaceChildren(Object.assign(document.createElement("span"), { className: "outline", textContent: text.data }));
      [...text.data].forEach((ch, i) => {
        if (ch === " ") return;
        const range = document.createRange();
        range.setStart(text, i); range.setEnd(text, i + 1);
        const r = range.getBoundingClientRect(), m = pen.measureText(ch), box = document.createElement("i");
        const line = r.top - base.top + (r.height - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2 + m.fontBoundingBoxAscent;
        box.style.cssText = `left:${r.left - base.left - m.actualBoundingBoxLeft - 3}px;top:${line - m.actualBoundingBoxAscent - 3}px;width:${m.actualBoundingBoxLeft + m.actualBoundingBoxRight + 6}px;height:${m.actualBoundingBoxAscent + m.actualBoundingBoxDescent + 6}px`;
        view.append(box);
      });
    };
    build();
    name.append(view, beam);
    addEventListener("resize", build);
    const time = { duration: 1300, easing: "cubic-bezier(.5,.05,.3,1)" };
    view.animate([{ clipPath: "inset(-20% -5% -25% 0%)" }, { clipPath: "inset(-20% -5% -25% 105%)" }], time);
    beam.animate([{ left: "0%", opacity: 1 }, { left: "100%", opacity: 1, offset: 0.94 }, { left: "103%", opacity: 0 }], time);
    name.addEventListener("pointermove", (e) => {
      const r = name.getBoundingClientRect();
      view.style.setProperty("--nx", e.clientX - r.left + "px");
      view.style.setProperty("--ny", e.clientY - r.top + "px");
    });
  });

  // light on the ruled lines, and paper that leans toward the pointer
  if (!calm && matchMedia("(hover: hover)").matches) {
    const glow = document.createElement("div");
    glow.className = "glow";
    document.body.prepend(glow);
    addEventListener("pointermove", (e) => {
      glow.style.setProperty("--gx", e.clientX + "px");
      glow.style.setProperty("--gy", e.clientY + "px");
    }, { passive: true });
    all(".photo, .slip, .plot, .receipt, .case-media, .next").forEach((el) => {
      el.classList.add("lean");
      el.addEventListener("pointermove", (e) => {
        const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        el.style.setProperty("--ry", x * 9 + "deg");
        el.style.setProperty("--rx", -y * 7 + "deg");
      });
      el.addEventListener("pointerleave", () => { el.style.setProperty("--ry", "0deg"); el.style.setProperty("--rx", "0deg"); });
    });
  }

  // numbers count up once, and end on the text that was in the page
  if (!calm) all(".nums b, .case-stats b").forEach((el) => {
    const text = el.textContent, found = text.match(/\d[\d,]*(\.\d+)?/);
    if (!found) return;
    const goal = Number(found[0].replace(/,/g, "")), digits = (found[1] || ".").length - 1, commas = found[0].includes(",");
    onSight(el, () => {
      const t0 = performance.now();
      const step = (now) => {
        const t = Math.min(1, (now - t0) / 900);
        if (t === 1) { el.textContent = text; return; }
        const n = (goal * (1 - (1 - t) ** 3)).toFixed(digits);
        el.textContent = text.replace(found[0], commas ? Number(n).toLocaleString("en-US") : n);
        requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
  });

  // bars and columns grow when they come into view
  if (!calm) all(".bars, .cols").forEach((el) => onSight(el, () => el.classList.add("grow"), 0.2));

  // scenes that play once: the receipt and the kanji
  all("[data-play]:not(.print)").forEach((el) => {
    if (!calm) onSight(el, () => replay(el));
    $(".again", el)?.addEventListener("click", () => replay(el));
  });
  all("[data-l]").forEach((el) => {
    const light = (on) => all(`[data-l="${el.dataset.l}"]`).forEach((o) => o.classList.toggle("lit", on));
    el.addEventListener("pointerenter", () => light(true));
    el.addEventListener("pointerleave", () => light(false));
  });

  // loans: 100 dots for each tenth of the test loans, at the measured failure rate
  const cv = $("#dots"), cut = $("#cut");
  if (cv && cut) {
    const rates = cv.dataset.rates.split(",").map(Number), sum = rates.reduce((a, b) => a + b);
    const g = cv.getContext("2d");
    let W = 0, H = 0, seed = 9;
    const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const dots = rates.flatMap((rate, c) => {
      const bad = new Set();
      while (bad.size < Math.round(rate)) bad.add(Math.floor(rnd() * 100));
      return Array.from({ length: 100 }, (_, i) => ({ c, i, bad: bad.has(i), sx: rnd(), sy: rnd(), wait: rnd() * 0.45 }));
    }).sort((a, b) => a.bad - b.bad);
    dots.forEach((o) => Object.assign(o, { vx: 0, vy: 0, a: 1 }));
    let mouse = null, live = false;
    const home = (o) => {
      const cw = W / 10, s = Math.min(cw / 6.2, H / 21.5);
      return [(o.c + 0.5) * cw + ((o.i % 5) - 2) * s, H - 8 - Math.floor(o.i / 5) * s * 1.03, s];
    };
    const paint = () => {
      const from = 10 - cut.value;
      g.clearRect(0, 0, W, H);
      for (const o of dots) {
        const [hx, hy, s] = home(o);
        g.fillStyle = o.bad ? "#d92b1c" : "#0b6350";
        if (o.c >= from) { g.globalAlpha = 0.16; g.beginPath(); g.arc(hx, hy, s * (o.bad ? 0.5 : 0.36), 0, 7); g.fill(); }
        if (o.a < 0.02) continue;
        g.globalAlpha = o.a;
        g.beginPath(); g.arc(o.x, o.y, s * (o.bad ? 0.5 : 0.36), 0, 7); g.fill();
      }
      g.globalAlpha = 1;
    };
    const settle = () => {
      const from = 10 - cut.value;
      for (const o of dots) { [o.x, o.y] = home(o); o.vx = o.vy = 0; o.a = o.c >= from ? 0 : 1; }
      paint();
    };
    let last = 0;
    const tick = (now) => {
      const from = 10 - cut.value, steps = Math.min(4, Math.max(1, Math.round((now - last) / 8.3)));
      let moving = Boolean(mouse);
      last = now;
      for (let k = 0; k < steps; k++) for (const o of dots) {
        const [hx, hy] = home(o);
        if (o.c >= from) {
          if (o.a <= 0) continue;
          o.vy += 0.16 + o.wait * 0.2; o.x += o.vx; o.y += o.vy;
          o.a = o.y > H + 6 ? 0 : Math.max(0, o.a - 0.006);
          moving = true;
          continue;
        }
        if (o.a <= 0) { o.x = hx; o.y = -12 - o.wait * 120; o.vx = o.vy = 0; }
        o.a = 1;
        if (mouse) {
          const dx = o.x - mouse[0], dy = o.y - mouse[1], d = Math.hypot(dx, dy) || 1;
          if (d < 46) { const push = (1 - d / 46) * 0.9; o.vx += (dx / d) * push; o.vy += (dy / d) * push; }
        }
        o.vx = (o.vx + (hx - o.x) * 0.02) * 0.84; o.vy = (o.vy + (hy - o.y) * 0.02) * 0.84;
        o.x += o.vx; o.y += o.vy;
        if (Math.abs(o.vx) + Math.abs(o.vy) + Math.abs(hx - o.x) + Math.abs(hy - o.y) > 0.15) moving = true;
      }
      paint();
      live = moving && onscreen;
      if (live) requestAnimationFrame(tick); else if (!moving) settle();
    };
    let onscreen = true;
    const wake = () => { if (calm) return settle(); if (!live) { live = true; last = performance.now(); requestAnimationFrame(tick); } };
    new IntersectionObserver(([e]) => { onscreen = e.isIntersecting; if (onscreen) wake(); }).observe(cv);
    const size = () => {
      const d = Math.min(2, devicePixelRatio || 1);
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * d; cv.height = H * d;
      g.setTransform(d, 0, 0, d, 0, 0);
      settle();
    };
    const update = () => {
      const n = Number(cut.value), a = rates.slice(10 - n).reduce((x, y) => x + y, 0);
      $("#n").textContent = n;
      $("#res").innerHTML = fill(cut.dataset.res, { a: Math.round((a / sum) * 100), n: n * 10 });
      wake();
    };
    const column = (e) => Math.min(9, Math.max(0, Math.floor((e.offsetX / W) * 10)));
    size();
    addEventListener("resize", size);
    redraw = paint;
    cut.addEventListener("input", update);
    cv.addEventListener("pointermove", (e) => {
      const c = column(e);
      mouse = e.pointerType === "mouse" ? [e.offsetX, e.offsetY] : null;
      wake();
      $("#tell").textContent = fill(cv.dataset.tell, { g: c + 1, r: cv.dataset.rates.split(",")[c] });
    });
    cv.addEventListener("click", (e) => { cut.value = 10 - Math.max(1, column(e)); update(); });
    cv.addEventListener("pointerleave", () => (mouse = null));
    if (!calm) onSight(cv, () => {
      for (const o of dots) { o.x = o.sx * W; o.y = o.sy * H; }
      wake();
    });
  }

  // kanji: trace over the strokes
  const pad = $("#trace");
  if (pad) {
    const svg = $(".genko svg"), pen = pad.getContext("2d");
    let down = false;
    const fit = () => {
      pad.width = svg.clientWidth; pad.height = svg.clientHeight;
      Object.assign(pen, { lineWidth: 9, lineCap: "round", lineJoin: "round", strokeStyle: "#2140c8" });
    };
    const wipe = () => pen.clearRect(0, 0, pad.width, pad.height);
    fit();
    addEventListener("resize", () => { if (pad.width !== svg.clientWidth) fit(); });
    pad.addEventListener("pointerdown", (e) => { down = true; pad.setPointerCapture(e.pointerId); pen.beginPath(); pen.moveTo(e.offsetX, e.offsetY); });
    pad.addEventListener("pointermove", (e) => { if (down) { pen.lineTo(e.offsetX, e.offsetY); pen.stroke(); } });
    pad.addEventListener("pointerup", () => (down = false));
    pad.addEventListener("pointercancel", () => (down = false));
    $("#wipe").addEventListener("click", wipe);
    $("#nextk").addEventListener("click", () => { all(".kj").forEach((k) => k.toggleAttribute("hidden")); wipe(); replay($(".genko")); });
  }

  // comic panel: the pointer is a lens; a tap or Enter shows the whole translation
  const lens = $(".lens");
  if (lens) {
    const flip = () => lens.setAttribute("aria-pressed", String(lens.getAttribute("aria-pressed") !== "true"));
    lens.addEventListener("pointermove", (e) => {
      const r = lens.getBoundingClientRect();
      lens.style.setProperty("--cx", ((e.clientX - r.left) / r.width) * 100 + "%");
      lens.style.setProperty("--cy", ((e.clientY - r.top) / r.height) * 100 + "%");
    });
    lens.addEventListener("click", flip);
    lens.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); flip(); } });
  }

  // letters to the right office: baseline against the router
  const send = $("#deliver"), tray = $("#tray"), env = $("#env");
  if (send && tray && env) {
    let mine = false;
    send.addEventListener("click", () => {
      mine = !mine;
      env.className = "env " + (mine ? "new" : "first");
      tray.innerHTML = mine ? tray.dataset.b : tray.dataset.a;
      send.textContent = mine ? send.dataset.b : send.dataset.a;
    });
  }

  const card = $(".flash");
  card?.addEventListener("click", () => card.setAttribute("aria-expanded", String(card.getAttribute("aria-expanded") !== "true")));

  // a small game: a random map, and a character that finds its own way with A*
  const world = $("#world"), score = $("#score");
  if (world && score) {
    const g = world.getContext("2d"), COLS = 20, ROWS = 13;
    const key = (x, y) => y * COLS + x;
    let map, coins, hero, path, seen, seenAt, got, size, busy = false;
    const open = (x, y) => x >= 0 && y >= 0 && x < COLS && y < ROWS && map[key(x, y)] === 0;
    const near = [[1, 0], [-1, 0], [0, 1], [0, -1]];
    const reach = (sx, sy) => {
      const found = new Set([key(sx, sy)]), todo = [[sx, sy]];
      while (todo.length) {
        const [x, y] = todo.pop();
        for (const [a, b] of near) if (open(x + a, y + b) && !found.has(key(x + a, y + b))) { found.add(key(x + a, y + b)); todo.push([x + a, y + b]); }
      }
      return found;
    };
    const generate = () => {
      let land;
      do { // 1 is water, 2 is a tree: random noise, smoothed until it forms lakes
        map = Array.from({ length: COLS * ROWS }, () => (Math.random() < 0.4 ? 1 : 0));
        for (let n = 0; n < 3; n++) map = map.map((_, i) => {
          const x = i % COLS, y = (i / COLS) | 0;
          let wet = 0;
          for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) if (map[key(x + a, y + b)] === 1 && x + a >= 0 && x + a < COLS) wet++;
          return wet > 4 ? 1 : 0;
        });
        map = map.map((v) => (v === 0 && Math.random() < 0.13 ? 2 : v));
        map[key(2, 6)] = 0;
        land = [...reach(2, 6)];
      } while (land.length < 120);
      coins = new Set();
      while (coins.size < 5) { const i = land[(Math.random() * land.length) | 0]; if (i !== key(2, 6)) coins.add(i); }
      hero = { x: 2, y: 6 }; path = []; seen = []; seenAt = 0; got = 0;
      say("go");
    };
    const say = (what) => { score.textContent = fill(score.dataset[what], { c: got }); };
    const find = (sx, sy, tx, ty) => {
      const guess = (x, y) => Math.abs(x - tx) + Math.abs(y - ty);
      const todo = [{ x: sx, y: sy, g: 0, f: guess(sx, sy) }], cost = new Map([[key(sx, sy), 0]]), from = new Map(), order = [];
      while (todo.length) {
        todo.sort((a, b) => a.f - b.f || b.g - a.g);
        const now = todo.shift();
        order.push(key(now.x, now.y));
        if (now.x === tx && now.y === ty) {
          const steps = [];
          for (let k = key(tx, ty); k !== key(sx, sy); k = from.get(k)) steps.unshift([k % COLS, (k / COLS) | 0]);
          return [steps, order];
        }
        for (const [a, b] of near) {
          const x = now.x + a, y = now.y + b, k = key(x, y), c = now.g + 1;
          if (open(x, y) && c < (cost.get(k) ?? Infinity)) { cost.set(k, c); from.set(k, key(now.x, now.y)); todo.push({ x, y, g: c, f: c + guess(x, y) }); }
        }
      }
      return [null, order];
    };
    const box = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x * size, y * size, w * size, h * size); };
    const paint = (now) => {
      for (let y = 0; y < ROWS; y++) for (let x = 0; x < COLS; x++) {
        const v = map[key(x, y)];
        box(x, y, 1.02, 1.02, v === 1 ? "#4f8f9d" : (x + y) % 2 ? "#a9c48a" : "#a3bf84");
        if (v === 1 && (x * 7 + y * 3) % 5 === 0) box(x + 0.2, y + 0.45, 0.5, 0.08, "#83b7c1");
        if (v === 2) { box(x + 0.42, y + 0.6, 0.18, 0.35, "#6b4b33"); box(x + 0.14, y + 0.22, 0.74, 0.45, "#2f6b48"); box(x + 0.28, y + 0.06, 0.46, 0.3, "#3b8058"); }
      }
      const shown = calm ? 0 : Math.min(seen.length, (now - seenAt) / 6);
      const fade = Math.max(0, 1 - (now - seenAt) / 1400);
      g.globalAlpha = 0.4 * fade;
      for (let i = 0; i < shown; i++) box((seen[i] % COLS) + 0.12, ((seen[i] / COLS) | 0) + 0.12, 0.76, 0.76, "#f1d36b");
      g.globalAlpha = 1;
      for (const [x, y] of path) box(x + 0.4, y + 0.4, 0.2, 0.2, "#fafbf9");
      for (const i of coins) { box((i % COLS) + 0.3, ((i / COLS) | 0) + 0.26, 0.4, 0.48, "#8a6510"); box((i % COLS) + 0.34, ((i / COLS) | 0) + 0.3, 0.32, 0.4, "#ffd54a"); }
      const hop = path.length ? Math.abs(Math.sin(now / 70)) * 0.08 : 0, x = hero.x, y = hero.y - hop;
      box(x + 0.22, hero.y + 0.86, 0.56, 0.1, "#0003");
      box(x + 0.28, y + 0.46, 0.44, 0.36, "#d92b1c"); box(x + 0.3, y + 0.14, 0.4, 0.34, "#f0c8a0"); box(x + 0.26, y + 0.06, 0.48, 0.16, "#16211e");
      box(x + 0.38, y + 0.3, 0.06, 0.08, "#16211e"); box(x + 0.56, y + 0.3, 0.06, 0.08, "#16211e"); box(x + 0.3, y + 0.8, 0.14, 0.14, "#16211e"); box(x + 0.56, y + 0.8, 0.14, 0.14, "#16211e");
    };
    let last = 0;
    const step = (now) => {
      let left = calm ? Infinity : Math.min(50, now - last) * 0.0085;
      last = now;
      while (path.length && left > 0) {
        const [tx, ty] = path[0], d = Math.abs(tx - hero.x) + Math.abs(ty - hero.y);
        if (d > left) { hero.x += Math.sign(tx - hero.x) * left; hero.y += Math.sign(ty - hero.y) * left; break; }
        hero.x = tx; hero.y = ty; left -= d; path.shift();
        if (coins.delete(key(tx, ty))) { got++; say(got === 5 ? "win" : "go"); }
      }
      paint(now);
      busy = path.length > 0 || (!calm && now - seenAt < 1400);
      if (busy) requestAnimationFrame(step);
    };
    const wake = () => { if (!busy) { busy = true; last = performance.now(); requestAnimationFrame(step); } };
    const walk = (x, y) => {
      const sx = Math.round(hero.x), sy = Math.round(hero.y);
      const [steps, order] = open(x, y) ? find(sx, sy, x, y) : [null, []];
      if (!steps) { say("no"); return; }
      hero.x = path.length ? hero.x : sx; hero.y = path.length ? hero.y : sy;
      path = [[sx, sy], ...steps]; seen = order; seenAt = performance.now();
      say(got === 5 ? "win" : "go");
      wake();
    };
    const fit = () => {
      const d = Math.min(2, devicePixelRatio || 1);
      size = world.clientWidth / COLS;
      world.width = world.clientWidth * d; world.height = size * ROWS * d;
      g.setTransform(d, 0, 0, d, 0, 0);
      paint(performance.now());
    };
    generate();
    fit();
    addEventListener("resize", fit);
    world.addEventListener("click", (e) => walk(Math.floor(e.offsetX / size), Math.floor(e.offsetY / size)));
    world.addEventListener("keydown", (e) => {
      const go = { ArrowRight: [1, 0], ArrowLeft: [-1, 0], ArrowDown: [0, 1], ArrowUp: [0, -1] }[e.key];
      if (!go) return;
      e.preventDefault();
      const x = Math.round(hero.x) + go[0], y = Math.round(hero.y) + go[1];
      if (!path.length && open(x, y)) walk(x, y);
    });
    $("#newmap").addEventListener("click", () => { generate(); paint(performance.now()); });
    // when it first comes into view, walk to the nearest coin so people see what it does
    if (!calm) onSight(world, () => {
      const best = [...coins].map((i) => [i, find(2, 6, i % COLS, (i / COLS) | 0)[0].length]).sort((a, b) => a[1] - b[1])[0][0];
      if (!path.length && got === 0) walk(best % COLS, (best / COLS) | 0);
    }, 0.5);
  }

  // clips play while they are on screen, unless the visitor paused them or asked for less motion or data
  all(".print").forEach((box) => {
    const video = $("video", box), b = document.createElement("button");
    let held = calm || Boolean(navigator.connection?.saveData);
    const label = () => (b.textContent = video.paused ? box.dataset.play : box.dataset.pause);
    b.type = "button";
    b.className = "pp";
    b.addEventListener("click", () => { held = !video.paused; if (held) video.pause(); else video.play().catch(() => {}); });
    video.addEventListener("play", label);
    video.addEventListener("pause", label);
    label();
    box.append(b);
    new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) video.pause();
      else if (!held) video.play().catch(() => {});
    }, { threshold: 0.3 }).observe(video);
  });
})();
