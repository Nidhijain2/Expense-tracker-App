import { getJwt, getMcpToken } from "./auth";

const BASE = `${import.meta.env.VITE_API_URL}/api`;

export async function sendMessage(message, history) {
  const res = await fetch(`${BASE}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${getJwt()}`,
    },
    body: JSON.stringify({
      message,
      mcp_token: getMcpToken(),
      history,
    }),
  });
  if (!res.ok) throw new Error("Chat request failed");
  return res.json();
}
