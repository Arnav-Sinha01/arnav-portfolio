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
    all(".photo, .print, .slip, .plot, .receipt, .case-media, .next").forEach((el) => {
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
