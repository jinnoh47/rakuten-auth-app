import { useState } from "react";
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import SignUp from "./pages/SignUp";
import SignIn from "./pages/SignIn";
import Profile from "./pages/Profile";
import ProtectedRoute from "./components/ProtectedRoute";

export default function App() {
  // token을 메모리에 저장 (state)
  const [token, setToken] = useState<string | null>(null);

  const handleLogin = (newToken: string) => {
    setToken(newToken);
  };

  const handleLogout = () => {
    setToken(null);
  };

  return (
    <BrowserRouter>
      <Routes>
        {/* 기본 경로 → 로그인 페이지로 */}
        <Route path="/" element={<Navigate to="/signin" />} />

        {/* 회원가입 */}
        <Route path="/signup" element={<SignUp />} />

        {/* 로그인 */}
        <Route path="/signin" element={<SignIn onLogin={handleLogin} />} />

        {/* 프로필 (protected) */}
        <Route
          path="/profile"
          element={
            <ProtectedRoute token={token}>
              <Profile token={token!} onLogout={handleLogout} />
            </ProtectedRoute>
          }
        />
      </Routes>
    </BrowserRouter>
  );
}