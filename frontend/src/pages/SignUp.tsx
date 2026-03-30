import { useState } from "react";
import { signup } from "../api";
import { useNavigate, Link } from "react-router-dom";


// Sign up form — creates new account, redirects to sign-in on success
export default function SignUp() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError("");

    try {
      await signup({ email, password });
      navigate("/signin");
    } catch (err: any) {
      setError(err.response?.data?.detail || "Sign up failed");
    }
  };

  return (
    <div style={{ maxWidth: 380, margin: "60px auto", padding: 24 }}>
      <h2>Sign Up</h2>
      <form onSubmit={handleSubmit}>
        <div style={{ marginBottom: 14 }}>
          <label>Email</label>
          <input
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
            style={{ display: "block", width: "100%", padding: 8, marginTop: 4 }}
          />
        </div>
        <div style={{ marginBottom: 14 }}>
          <label>Password (min 8 characters)</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
            minLength={8}
            style={{ display: "block", width: "100%", padding: 8, marginTop: 4 }}
          />
        </div>
        {error && <p style={{ color: "crimson", fontSize: 14 }}>{error}</p>}
        <button type="submit" style={{ padding: "8px 20px" }}>Sign Up</button>
      </form>
      <p style={{ marginTop: 14, fontSize: 14 }}>
        Already have an account? <Link to="/signin">Sign In</Link>
      </p>
    </div>
  );
}