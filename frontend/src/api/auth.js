const BASE = `${import.meta.env.VITE_API_URL}/api/auth`;

export async function register(username, password) {
  const res = await fetch(`${BASE}/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  return res.json();
}

export async function login(username, password) {
  const res = await fetch(`${BASE}/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  if (!res.ok) throw new Error("Invalid credentials");
  const data = await res.json();
  localStorage.setItem("jwt", data.jwt);
  localStorage.setItem("mcp_token", data.mcp_token);
  localStorage.setItem("username", data.username);
  return data;
}

export function logout() {
  localStorage.clear();
}

export function getJwt() {
  return localStorage.getItem("jwt");
}

export function getMcpToken() {
  return localStorage.getItem("mcp_token");
}
