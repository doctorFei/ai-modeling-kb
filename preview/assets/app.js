(function () {
  const qs = (s, el = document) => el.querySelector(s);
  const qsa = (s, el = document) => [...el.querySelectorAll(s)];

  function toast(msg) {
    let el = qs(".toast");
    if (!el) {
      el = document.createElement("div");
      el.className = "toast";
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add("is-on");
    clearTimeout(toast._t);
    toast._t = setTimeout(() => el.classList.remove("is-on"), 1400);
  }

  async function copyText(text, btn) {
    try {
      await navigator.clipboard.writeText(text);
    } catch (err) {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
    }
    if (btn) {
      const old = btn.textContent;
      btn.textContent = "已复制";
      btn.classList.add("is-copied");
      setTimeout(() => {
        btn.textContent = old;
        btn.classList.remove("is-copied");
      }, 1400);
    }
    toast("已复制到剪贴板");
  }

  function enhanceCodeBlocks() {
    qsa(".prose pre").forEach((pre, i) => {
      if (pre.parentElement.classList.contains("prompt-block")) return;
      const wrap = document.createElement("div");
      wrap.className = "prompt-block";
      pre.parentNode.insertBefore(wrap, pre);
      wrap.appendChild(pre);
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "copy-btn";
      btn.textContent = i === 0 ? "复制提示词" : "复制";
      btn.addEventListener("click", () => copyText(pre.innerText.replace(/\n$/, ""), btn));
      wrap.appendChild(btn);
    });
  }

  function catalog() {
    const search = qs("[data-search]");
    const pills = qsa("[data-filter]");
    const cards = qsa("[data-card]");
    const groups = qsa("section.group[data-group]");
    const empty = qs("[data-empty]");
    if (!cards.length) return;

    let source = "all";
    let tag = "all";
    let q = "";

    function apply() {
      const needle = q.trim().toLowerCase();
      let shown = 0;
      cards.forEach((card) => {
        const okSource = source === "all" || card.dataset.group === source;
        const tags = (card.dataset.tags || "").split("|");
        const okTag = tag === "all" || tags.includes(tag);
        const hay = (card.dataset.hay || "");
        const okQ = !needle || hay.includes(needle);
        const on = okSource && okTag && okQ;
        card.classList.toggle("is-hidden", !on);
        if (on) shown += 1;
      });
      groups.forEach((g) => {
        const any = qsa("[data-card]", g).some((c) => !c.classList.contains("is-hidden"));
        g.classList.toggle("is-hidden", !any);
      });
      if (empty) empty.classList.toggle("is-shown", shown === 0);
    }

    pills.forEach((btn) => {
      btn.addEventListener("click", () => {
        const kind = btn.dataset.filterKind;
        const value = btn.dataset.filter;
        if (kind === "source") source = value;
        if (kind === "tag") tag = value;
        qsa(`[data-filter-kind="${kind}"]`).forEach((b) => b.classList.toggle("is-on", b === btn));
        apply();
      });
    });
    if (search) {
      search.addEventListener("input", () => {
        q = search.value;
        apply();
      });
    }
    apply();
  }

  enhanceCodeBlocks();
  catalog();
})();
