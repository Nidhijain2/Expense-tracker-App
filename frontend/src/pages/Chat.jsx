import { useState } from "react";
import { sendMessage } from "../api/chat";

export default function Chat() {
  const [messages, setMessages] = useState([
    { role: "assistant", content: "Hi! I'm your expense assistant. Tell me what you spent today 💬" }
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  // Build history in OpenAI format (exclude the first greeting)
  const getHistory = () =>
    messages.slice(1).map((m) => ({ role: m.role, content: m.content }));

  const handleSend = async () => {
    const text = input.trim();
    if (!text || loading) return;

    const userMsg = { role: "user", content: text };
    setMessages((prev) => [...prev, userMsg]);
    setInput("");
    setLoading(true);

    try {
      const data = await sendMessage(text, getHistory());
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: data.reply, tool_calls: data.tool_calls },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Something went wrong. Please try again." },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: 700, margin: "0 auto", padding: "24px 16px", display: "flex", flexDirection: "column", height: "90vh" }}>
      <h2 style={{ marginBottom: 16 }}>Expense Assistant</h2>

      {/* Messages */}
      <div style={{ flex: 1, overflowY: "auto", display: "flex", flexDirection: "column", gap: 12, marginBottom: 16 }}>
        {messages.map((m, i) => (
          <div key={i} style={{ display: "flex", justifyContent: m.role === "user" ? "flex-end" : "flex-start" }}>
            <div style={{
              maxWidth: "75%",
              padding: "10px 14px",
              borderRadius: m.role === "user" ? "16px 16px 4px 16px" : "16px 16px 16px 4px",
              background: m.role === "user" ? "var(--color-background-info)" : "var(--color-background-secondary)",
              color: "var(--color-text-primary)",
              fontSize: 15,
              lineHeight: 1.5,
            }}>
              {m.content}
              {/* Show which MCP tools were called */}
              {m.tool_calls?.length > 0 && (
                <div style={{ marginTop: 8, fontSize: 12, color: "var(--color-text-tertiary)", borderTop: "1px solid var(--color-border-tertiary)", paddingTop: 6 }}>
                  {m.tool_calls.map((tc, j) => (
                    <span key={j} style={{ marginRight: 8, background: "var(--color-background-tertiary)", borderRadius: 4, padding: "2px 6px" }}>
                      🔧 {tc.tool}
                    </span>
                  ))}
                </div>
              )}
            </div>
          </div>
        ))}
        {loading && (
          <div style={{ color: "var(--color-text-tertiary)", fontSize: 14 }}>Thinking...</div>
        )}
      </div>

      {/* Input */}
      <div style={{ display: "flex", gap: 8 }}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
          placeholder="e.g. I spent ₹500 on groceries today"
          style={{
            flex: 1, padding: "10px 14px", borderRadius: 10,
            border: "1px solid var(--color-border-secondary)",
            background: "var(--color-background-secondary)",
            color: "var(--color-text-primary)", fontSize: 15
          }}
        />
        <button
          onClick={handleSend}
          disabled={loading}
          style={{
            padding: "10px 20px", borderRadius: 10, border: "none",
            background: "var(--color-background-info)", color: "var(--color-text-info)",
            cursor: "pointer", fontSize: 15, fontWeight: 500
          }}
        >
          Send
        </button>
      </div>
    </div>
  );
}
