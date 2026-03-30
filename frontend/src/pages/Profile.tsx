import { useEffect, useState } from "react";
import { getMe } from "../api";
import type { UserResponse } from "../api";

interface Props {
  token: string;
  onLogout: () => void;
}

// Protected profile page — fetches user data on mount, sign out clears token

export default function Profile({ token, onLogout }: Props) {
  const [user, setUser] = useState<UserResponse | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    getMe(token)
      .then((res) => setUser(res.data))
      .catch(() => setError("Failed to load profile"));
  }, [token]);

  return (
    <div style={{ maxWidth: 380, margin: "60px auto", padding: 24 }}>
      <h2>Profile</h2>
      {error && <p style={{ color: "crimson", fontSize: 14 }}>{error}</p>}
      {user ? (
        <div>
          <p><strong>ID:</strong> {user.id}</p>
          <p><strong>Email:</strong> {user.email}</p>
        </div>
      ) : (
        <p>Loading...</p>
      )}
      <button onClick={onLogout} style={{ marginTop: 20, padding: "8px 20px" }}>
        Sign Out
      </button>
    </div>
  );
}