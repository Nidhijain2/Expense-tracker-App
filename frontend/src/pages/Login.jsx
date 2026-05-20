import { useState } from "react";
import { login } from "../api/auth";
import { useNavigate, Link } from "react-router-dom";

export default function Login() {
  const [form, setForm] = useState({ username: "", password: "" });
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async () => {
    try {
      await login(form.username, form.password);
      navigate("/chat");
    } catch {
      setError("Invalid username or password");
    }
  };

  return (
    <div style={{ maxWidth: 380, margin: "80px auto", padding: 32, borderRadius: 16, border: "1px solid var(--color-border-tertiary)", background: "var(--color-background-secondary)" }}>
      <h2 style={{ marginBottom: 24 }}>Sign in</h2>
      {error && <p style={{ color: "var(--color-text-danger)", marginBottom: 12 }}>{error}</p>}
      <input placeholder="Username" value={form.username}
        onChange={e => setForm({ ...form, username: e.target.value })}
        style={inputStyle} />
      <input placeholder="Password" type="password" value={form.password}
        onChange={e => setForm({ ...form, password: e.target.value })}
        onKeyDown={e => e.key === "Enter" && handleSubmit()}
        style={inputStyle} />
      <button onClick={handleSubmit} style={btnStyle}>Login</button>
      <p style={{ marginTop: 16, fontSize: 14, color: "var(--color-text-secondary)" }}>
        No account? <Link to="/register">Register</Link>
      </p>
    </div>
  );
}

const inputStyle = {
  width: "100%", padding: "10px 12px", marginBottom: 12, borderRadius: 8,
  border: "1px solid var(--color-border-secondary)",
  background: "var(--color-background-primary)", color: "var(--color-text-primary)",
  fontSize: 15, boxSizing: "border-box"
};
const btnStyle = {
  width: "100%", padding: "11px", borderRadius: 8, border: "none",
  background: "var(--color-background-info)", color: "var(--color-text-info)",
  fontSize: 15, fontWeight: 500, cursor: "pointer"
};
