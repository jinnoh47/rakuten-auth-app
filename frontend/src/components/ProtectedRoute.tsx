import { Navigate } from "react-router-dom";

interface Props {
  token: string | null;
  children: React.ReactNode;
}



export default function ProtectedRoute({ token, children }: Props) {
  if (!token) {
    // token 없으면 → 로그인 페이지로 강제 이동
    return <Navigate to="/signin" />;
  }

  // token 있으면 → 원래 페이지 보여줌
  return <>{children}</>;
}