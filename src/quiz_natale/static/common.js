// Shared helpers for the TV and the player page. Text always goes in with textContent.

// One per tier, in declaration order: gold, silver, bronze, then the groups.
const COLORS = ["#d99a00", "#7c8aa5", "#c2662d", "#4f46e5", "#0891b2", "#9333ea"];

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

/** Colour of a category, by its position in the declaration order. */
function colorOf(categories, name) {
  const index = categories.findIndex((c) => c.name === name);
  return COLORS[Math.max(index, 0) % COLORS.length];
}

/** Robot shown for players in the lobby. */
const ROBOT = { name: "Robot", avatar: "robot.svg" };

function categoryOf(categories, name) {
  return categories.find((c) => c.name === name);
}

/** A tier's robot (or the lobby robot) as an image of the given size. */
function avatar(category, size) {
  return el("img", {
    src: `/static/img/tiers/${category.avatar}`,
    width: size,
    height: size,
    alt: category.name,
    class: "avatar",
  });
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
