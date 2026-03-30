import { useState } from "react";
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import SignUp from "./pages/SignUp";
import SignIn from "./pages/SignIn";
import Profile from "./pages/Profile";
import ProtectedRoute from "./components/ProtectedRoute";

// Root component — holds JWT in state, routes pages, passes auth callbacks

export default function App() {
  const [token, setToken] = useState<string | null>(null);

  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Navigate to="/signin" />} />
        <Route path="/signup" element={<SignUp />} />
        <Route path="/signin" element={<SignIn onLogin={setToken} />} />
        <Route
          path="/profile"
          element={
            <ProtectedRoute token={token}>
              <Profile token={token!} onLogout={() => setToken(null)} />
            </ProtectedRoute>
          }
        />
      </Routes>
    </BrowserRouter>
  );
}