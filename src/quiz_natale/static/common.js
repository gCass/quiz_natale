// Shared helpers for the TV and the player page. Text always goes in with textContent.

const SVG = "http://www.w3.org/2000/svg";
const COLORS = ["#c8372d", "#2f6f8f", "#c9961f", "#5b8a4a", "#8a5a9c", "#d9772e"];

/** Element with attributes and children (strings become text nodes). */
// SVGs are pixel art, scaled without smoothing; other images are photos.
function imageClass(name) {
  return name.endsWith(".svg") ? "pixel" : "photo";
}

// The question's image with its caption, or null.
function questionImage(q) {
  if (!q.image) return null;
  return el(
    "figure",
    { class: "qfigure" },
    el("img", { src: `/static/img/${q.image}`, alt: q.caption ?? "", class: `qimage ${imageClass(q.image)}` }),
    q.caption ? el("figcaption", {}, q.caption) : null,
  );
}

function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) {
    if (value === null || value === undefined || value === false) continue;
    if (key === "style") node.style.cssText = value;
    else if (key.startsWith("on")) node.addEventListener(key.slice(2), value);
    else node.setAttribute(key, value === true ? "" : value);
  }
  for (const child of children.flat()) {
    if (child === null || child === undefined || child === false) continue;
    node.append(typeof child === "string" || typeof child === "number" ? String(child) : child);
  }
  return node;
}

function svg(tag, attrs = {}) {
  const node = document.createElementNS(SVG, tag);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, value);
  return node;
}

/** Colour of a category, by its position in the declaration order. */
function colorOf(categories, name) {
  const index = categories.findIndex((c) => c.name === name);
  return COLORS[Math.max(index, 0) % COLORS.length];
}

/** Pixel-art traveller shown for players before they have a category. */
const TRAVELLER = {
  name: "?",
  palette: { k: "#2b2522", y: "#d9a82e", w: "#fbf7ee", s: "#cfc7b8" },
  avatar: [
    "....kk....",
    "..kkyykk..",
    ".kyyyyyyk.",
    "kkkkkkkkkk",
    "...kwwk...",
    "...kwwk...",
    "..kkkkkk..",
    ".kssssssk.",
    ".kssssssk.",
    ".kkkkkkkk.",
  ],
};

function categoryOf(categories, name) {
  return categories.find((c) => c.name === name);
}

/** A category's pixel-art avatar as SVG (one rect per horizontal run of a colour). */
function avatar(category, size) {
  const rows = category.avatar;
  const width = Math.max(...rows.map((r) => r.length));
  const node = svg("svg", {
    viewBox: `0 0 ${width} ${rows.length}`,
    width: size,
    height: size,
    "shape-rendering": "crispEdges",
    class: "avatar",
    role: "img",
    "aria-label": category.name,
  });
  rows.forEach((row, y) => {
    let x = 0;
    while (x < row.length) {
      const ch = row[x];
      let end = x + 1;
      while (end < row.length && row[end] === ch) end++;
      if (ch !== "." && category.palette[ch]) {
        node.append(svg("rect", { x, y, width: end - x, height: 1, fill: category.palette[ch] }));
      }
      x = end;
    }
  });
  return node;
}

/** Radar chart: one axis per category, ratings 0–100. */
function radar(categories, ratings, color) {
  const size = 300;
  const c = size / 2;
  const r = 105;
  const n = categories.length;
  const point = (i, value) => {
    const angle = -Math.PI / 2 + (i * 2 * Math.PI) / n;
    return [c + Math.cos(angle) * r * value, c + Math.sin(angle) * r * value];
  };
  const node = svg("svg", { viewBox: `0 0 ${size} ${size}`, class: "radar" });
  for (const ring of [0.25, 0.5, 0.75, 1]) {
    const points = categories.map((_, i) => point(i, ring).join(",")).join(" ");
    node.append(svg("polygon", { points, fill: "none", stroke: "#e3d9c8", "stroke-width": 1.5 }));
  }
  categories.forEach((cat, i) => {
    const [x, y] = point(i, 1);
    node.append(svg("line", { x1: c, y1: c, x2: x, y2: y, stroke: "#e3d9c8", "stroke-width": 1.5 }));
    const [lx, ly] = point(i, 1.22);
    const label = svg("text", {
      x: lx,
      y: ly,
      "text-anchor": "middle",
      "dominant-baseline": "middle",
      "font-family": "Dot, monospace",
      "font-size": 18,
      fill: "#2b2522",
    });
    label.textContent = `${cat.emoji} ${ratings[cat.name] ?? 0}`; // names can be long
    node.append(label);
  });
  const values = categories.map((cat, i) => point(i, (ratings[cat.name] ?? 0) / 100).join(","));
  node.append(
    svg("polygon", {
      points: values.join(" "),
      fill: color,
      "fill-opacity": 0.28,
      stroke: color,
      "stroke-width": 3,
      "stroke-linejoin": "round",
    }),
  );
  return node;
}

/** A player's card: avatar, name, category, rating, radar, ratings, rank. */
function playerCard(card, categories) {
  const category = categoryOf(categories, card.category);
  const color = colorOf(categories, card.category);
  return el(
    "div",
    { class: "card", style: `--cat: ${color}` },
    el(
      "div",
      { class: "head" },
      avatar(category, 96),
      el(
        "div",
        {},
        el("div", { class: "rating" }, String(card.rating)),
        el("div", { class: "who" }, card.name),
        el("div", { class: "cat" }, `${category.emoji} ${category.name}`),
      ),
    ),
    radar(categories, card.ratings, color),
    el(
      "div",
      { class: "stats" },
      categories.map((c) => el("span", { style: `color: ${colorOf(categories, c.name)}` }, `${c.emoji} ${c.name} ${card.ratings[c.name]}`)),
    ),
    el("div", { class: "rank" }, `#${card.rank} di ${card.members}`),
    category.seats && card.rank <= category.seats
      ? el("div", { class: "gift" }, `🎁 Ottiene il regalo #${card.rank} della categoria`)
      : null,
  );
}

/**
 * A WebSocket that reconnects every 2 s. `onOpen(send)` runs on every (re)connection.
 * Close code 4000 (replaced by another page) stops reconnecting and calls `onReplaced`.
 */
function connect(path, { onMessage, onOpen = () => {}, onStatus = () => {}, onReplaced = () => {} }) {
  const url = `${location.protocol === "https:" ? "wss" : "ws"}://${location.host}${path}`;
  let socket = null;
  const send = (message) => {
    if (socket && socket.readyState === WebSocket.OPEN) socket.send(JSON.stringify(message));
  };
  const open = () => {
    socket = new WebSocket(url);
    socket.onopen = () => {
      onStatus(true);
      onOpen(send);
    };
    socket.onmessage = (event) => onMessage(JSON.parse(event.data), send);
    socket.onclose = (event) => {
      onStatus(false);
      if (event.code === 4000) {
        onReplaced();
        return;
      }
      setTimeout(open, 2000);
    };
  };
  open();
  return { send, reopen: open };
}

/** Show a short message at the bottom of the screen. */
function toast(text) {
  let node = document.getElementById("toast");
  if (!node) {
    node = el("div", { id: "toast", class: "toast", hidden: true });
    document.body.append(node);
  }
  node.textContent = text;
  node.hidden = false;
  clearTimeout(toast.timer);
  toast.timer = setTimeout(() => (node.hidden = true), 3500);
}
