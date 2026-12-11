const ICON = {
  search: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
  pin: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
  cal: '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
  logo: '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4"><circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/><path d="M8 10.5h5M10.5 8v5"/></svg>',
  post: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/></svg>',
  check: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="m5 12 5 5 9-10"/></svg>',
  clock: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
  user: '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
  lock: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>',
  shield: '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/></svg>',
};

// icon for each category
const CAT_ICON = {
  "ID Card": '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="9" cy="12" r="2"/><path d="M14 10h4M14 14h3"/>',
  "Wallet": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18"/><circle cx="16.5" cy="14.5" r="1"/>',
  "Electronics": '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
  "Keys": '<circle cx="8" cy="15" r="4"/><path d="m11 12 8-8M16 7l2 2M14 9l2 2"/>',
  "Bag": '<path d="M5 8h14l-1 12H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
  "Clothing": '<path d="m8 4-5 3 2 4 2-1v10h10V10l2 1 2-4-5-3a4 4 0 0 1-8 0z"/>',
  "Books": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5"/>',
  "Other": '<rect x="4" y="7" width="16" height="13" rx="2"/><path d="M4 11h16M10 15h4"/>',
};
function catIcon(cat, size = 48) {
  return `<svg width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">${CAT_ICON[cat] || CAT_ICON.Other}</svg>`;
}

const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const fmtDate = (d) => d ? new Date(d + "T00:00:00").toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }) : "-";
const badge = (s) => `<span class="badge badge-${esc(s)}">${esc(s)}</span>`;
const qs = (k) => new URLSearchParams(location.search).get(k);

function requireLogin(adminOnly = false) {
  if (!Auth.token) { location.href = "index.html"; return false; }
  if (adminOnly && Auth.user?.role !== "admin") { location.href = "dashboard.html"; return false; }
  return true;
}

function renderNavbar(active) {
  const u = Auth.user || {};
  const links = [
  ["dashboard.html", "Home"],
  ["browse.html", "Browse"],
  ["my-posts.html", "My Posts"],
  ["my-claims.html", "My Claims"],
  ["team.html", "Our Team"],
];
  if (u.role === "admin") links.push(["admin.html", "Admin"]);
  const nav = document.createElement("nav");
  nav.className = "navbar";
  nav.innerHTML = `<div class="inner">
    <a class="brand" href="dashboard.html"><span class="logo">${ICON.logo}</span>CampusFind</a>
    <div class="nav-links">${links.map(([h, t]) => `<a href="${h}" class="${h === active ? "active" : ""}">${t}</a>`).join("")}</div>
    <div class="nav-user">
      <a class="btn btn-secondary btn-sm" href="post.html">+ Post Item</a>
      <span class="avatar" title="${esc(u.name)}">${esc((u.name || "?")[0])}</span>
      <button class="btn btn-outline btn-sm" id="logoutBtn">Logout</button>
    </div></div>`;
  document.body.prepend(nav);
  nav.querySelector("#logoutBtn").onclick = async () => {
    try { await API.logout(); } catch {}
    Auth.clear(); location.href = "index.html";
  };
}

function itemCard(it) {
  const thumb = it.image_url ? `<img src="${esc(it.image_url)}" alt="">` : catIcon(it.category);
  return `<a class="card item-card" href="detail.html?id=${it.id}">
    <div class="thumb ${it.type}">${thumb}</div>
    <div class="item-body">
      <div style="display:flex;gap:6px">${badge(it.type)}${it.status !== "open" ? badge(it.status) : ""}</div>
      <h3>${esc(it.name)}</h3>
      <div class="meta">${ICON.pin}${esc(it.location)}</div>
      <div class="meta">${ICON.cal}${fmtDate(it.date)}</div>
      <span class="btn btn-outline btn-sm btn-block">View Details</span>
    </div></a>`;
}

function toast(msg, isErr = false) {
  const t = document.createElement("div");
  t.className = "toast" + (isErr ? " err" : "");
  t.textContent = msg;
  document.body.appendChild(t);
  setTimeout(() => t.remove(), 3000);
}

// popup, returns the input values or null if cancel
function modal({ title, text = "", fields = [], okText = "OK", danger = false }) {
  return new Promise((resolve) => {
    const bg = document.createElement("div");
    bg.className = "modal-bg";
    bg.innerHTML = `<div class="card card-pad modal"><h3>${esc(title)}</h3>
      <p class="muted" style="margin-bottom:16px">${esc(text)}</p>
      ${fields.map((f) => `<div class="field"><label>${esc(f.label)}</label>
        ${f.type === "textarea" ? `<textarea class="input" name="${f.name}">${esc(f.value || "")}</textarea>`
          : `<input class="input" name="${f.name}" value="${esc(f.value || "")}">`}</div>`).join("")}
      <div class="actions" style="justify-content:flex-end">
        <button class="btn btn-outline" data-x>Cancel</button>
        <button class="btn ${danger ? "btn-danger" : "btn-primary"}" data-ok>${esc(okText)}</button></div></div>`;
    document.body.appendChild(bg);
    const close = (v) => { bg.remove(); resolve(v); };
    bg.querySelector("[data-x]").onclick = () => close(null);
    bg.querySelector("[data-ok]").onclick = () => {
      const vals = {};
      bg.querySelectorAll("[name]").forEach((el) => (vals[el.name] = el.value));
      close(vals);
    };
  });
}
