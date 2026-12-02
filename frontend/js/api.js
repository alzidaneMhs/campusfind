const Auth = {
  get token() { return localStorage.getItem("cf_token"); },
  get user() { try { return JSON.parse(localStorage.getItem("cf_user")); } catch { return null; } },
  save(token, user) { localStorage.setItem("cf_token", token); localStorage.setItem("cf_user", JSON.stringify(user)); },
  clear() { localStorage.removeItem("cf_token"); localStorage.removeItem("cf_user"); },
};

async function api(path, { method = "GET", body } = {}) {
  const headers = { "Content-Type": "application/json" };
  if (Auth.token) headers.Authorization = `Bearer ${Auth.token}`;
  let res;
  try {
    res = await fetch(`${window.API_BASE}${path}`, {
      method, headers, body: body ? JSON.stringify(body) : undefined,
    });
  } catch (e) {
    throw new Error("Cannot reach the server. Is the backend running?");
  }
  const data = await res.json().catch(() => ({}));
  if (res.status === 401 && !path.startsWith("/api/auth/")) {
    Auth.clear();
    location.href = "index.html";
  }
  if (!res.ok) throw new Error(data.error || `Request failed (${res.status})`);
  return data;
}

const API = {
  login: (email, password) => api("/api/auth/login", { method: "POST", body: { email, password } }),
  register: (payload) => api("/api/auth/register", { method: "POST", body: payload }),
  logout: () => api("/api/auth/logout", { method: "POST" }),
  stats: () => api("/api/stats"),
  categories: () => api("/api/categories"),
  // items
  items: (params = {}) => api("/api/items?" + new URLSearchParams(params)),
  myItems: () => api("/api/items/mine"),
  item: (id) => api(`/api/items/${id}`),
  createItem: (b) => api("/api/items", { method: "POST", body: b }),
  updateItem: (id, b) => api(`/api/items/${id}`, { method: "PUT", body: b }),
  deleteItem: (id) => api(`/api/items/${id}`, { method: "DELETE" }),
  // claims
  claims: (params = {}) => api("/api/claims?" + new URLSearchParams(params)),
  createClaim: (item_id, message) => api("/api/claims", { method: "POST", body: { item_id, message } }),
  updateClaim: (id, message) => api(`/api/claims/${id}`, { method: "PUT", body: { message } }),
  deleteClaim: (id) => api(`/api/claims/${id}`, { method: "DELETE" }),
  decide: (id, decision) => api(`/api/claims/${id}/decision`, { method: "PATCH", body: { decision } }),
  // users
  users: () => api("/api/users"),
  updateUser: (id, b) => api(`/api/users/${id}`, { method: "PUT", body: b }),
  deleteUser: (id) => api(`/api/users/${id}`, { method: "DELETE" }),
};
