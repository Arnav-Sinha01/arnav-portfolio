// The page works without this file: it adds the theme switch, the phone menu, closing the CV menu, copying the
// email address, chart tooltips and the current-section highlight in the top bar.
(() => {
  const root = document.documentElement;

  const theme = document.getElementById("theme");
  const sync = () => theme && theme.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
  sync();
  theme?.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    try { localStorage.setItem("theme", root.dataset.theme); } catch {}
    sync();
  });

  const menu = document.querySelector(".menu-btn");
  const nav = document.getElementById("nav");
  const setMenu = (open) => {
    menu?.setAttribute("aria-expanded", String(open));
    document.body.classList.toggle("nav-open", open);
  };
  menu?.addEventListener("click", () => setMenu(menu.getAttribute("aria-expanded") !== "true"));
  nav?.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });

  document.addEventListener("click", (e) => {
    document.querySelectorAll("details.pop[open]").forEach((d) => { if (!d.contains(e.target)) d.open = false; });
  });
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    document.querySelectorAll("details.pop[open]").forEach((d) => { d.open = false; d.querySelector("summary").focus(); });
    if (document.body.classList.contains("nav-open")) { setMenu(false); menu.focus(); }
  });

  document.querySelectorAll("[data-copy]").forEach((b) => {
    const label = b.textContent;
    b.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(b.dataset.copy);
        b.textContent = b.dataset.done;
        setTimeout(() => (b.textContent = label), 1600);
      } catch {}
    });
  });

  const tip = document.createElement("div");
  tip.className = "tip";
  tip.setAttribute("role", "tooltip");
  tip.hidden = true;
  document.body.append(tip);
  const place = (x, y) => {
    const r = tip.getBoundingClientRect();
    tip.style.left = Math.max(8, Math.min(x + 14, innerWidth - r.width - 8)) + "px";
    tip.style.top = Math.max(8, y - r.height - 12) + "px";
  };
  const show = (el, x, y) => { tip.textContent = el.dataset.tip; tip.hidden = false; place(x, y); };
  const hide = () => (tip.hidden = true);
  document.querySelectorAll("[data-tip]").forEach((el) => {
    el.addEventListener("pointerenter", (e) => show(el, e.clientX, e.clientY));
    el.addEventListener("pointermove", (e) => place(e.clientX, e.clientY));
    el.addEventListener("pointerleave", hide);
    el.addEventListener("focus", () => { const r = el.getBoundingClientRect(); show(el, r.left + 20, r.top); });
    el.addEventListener("blur", hide);
  });
  addEventListener("scroll", hide, { passive: true });

  const top = document.querySelector(".top");
  const onScroll = () => top?.classList.toggle("scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const links = [...document.querySelectorAll('.nav a[href*="#"]')];
  const targets = links.map((a) => document.getElementById(a.hash.slice(1))).filter(Boolean);
  if (targets.length && "IntersectionObserver" in window) {
    const seen = new Map();
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => seen.set(e.target.id, e.isIntersecting));
      const current = targets.find((t) => seen.get(t.id));
      links.forEach((a) => a.setAttribute("aria-current", String(!!current && a.hash === "#" + current.id)));
    }, { rootMargin: "-40% 0px -55% 0px" });
    targets.forEach((t) => io.observe(t));
  }
})();
