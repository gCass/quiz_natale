// Shared helpers for the TV and the player page. Text always goes in with textContent.

const SVG = "http://www.w3.org/2000/svg";
// One per tier, in declaration order: gold, silver, bronze, then the groups.
const COLORS = ["#ffd319", "#e6e9ff", "#ff9a52", "#2de2e6", "#ff71ce", "#b967ff"];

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

/** Pixel-art robot shown for players in the lobby. */
const ROBOT = {
  name: "?",
  palette: { k: "#0a0318", s: "#e6e9ff", g: "#9a94c4", c: "#2de2e6", y: "#ff2fa0" },
  avatar: [
    "....kk....",
    "....yk....",
    "..kkkkkk..",
    ".kssssssk.",
    ".kskckcsk.",
    ".kssssssk.",
    "..kkkkkk..",
    ".kggggggk.",
    "kkgkkkkgkk",
    ".kkk..kkk.",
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

/** "3°": a leaderboard position. */
function place(position) {
  return `${position}°`;
}

/** Question progress as a segmented energy bar: one segment per question. */
function energyBar(index, total) {
  const segments = Array.from({ length: total }, (_, i) =>
    el("span", { class: i < index ? "done" : i === index ? "now" : "" }),
  );
  return el("span", { class: "energy", role: "img", "aria-label": `Domanda ${index + 1} di ${total}` }, segments);
}

/** A player's result: tier avatar and name, description, position and score. */
function resultCard(result, categories) {
  const category = categoryOf(categories, result.category);
  const color = colorOf(categories, result.category);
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
        el("div", { class: "rating" }, place(result.position)),
        el("div", { class: "who" }, result.name),
        el("div", { class: "cat" }, `${category.emoji} ${category.name}`),
      ),
    ),
    el("p", { class: "desc" }, category.description),
    el(
      "div",
      { class: "rank" },
      `${place(result.position)} su ${result.players} · ${result.score}/${result.total} giuste`,
    ),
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
