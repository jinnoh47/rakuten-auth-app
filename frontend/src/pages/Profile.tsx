import { useEffect, useState } from "react";
import { getMe } from "../api";
import type { UserResponse } from "../api";

interface Props {
  token: string;
  onLogout: () => void;
}

export default function Profile({ token, onLogout }: Props) {
  const [user, setUser] = useState<UserResponse | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    // 페이지 열릴 때 자동으로 유저 정보 조회
    getMe(token)
      .then((res) => setUser(res.data))
      .catch(() => setError("Failed to load profile"));
  }, [token]);

  return (
    <div style={{ maxWidth: 400, margin: "80px auto", padding: 24 }}>
      <h1>Profile</h1>
      {error && <p style={{ color: "red" }}>{error}</p>}
      {user ? (
        <div>
          <p><strong>ID:</strong> {user.id}</p>
          <p><strong>Email:</strong> {user.email}</p>
        </div>
      ) : (
        <p>Loading...</p>
      )}
      <button onClick={onLogout} style={{ marginTop: 24, padding: "8px 24px" }}>
        Sign Out
      </button>
    </div>
  );
}