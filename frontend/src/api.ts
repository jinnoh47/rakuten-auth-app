import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8080",
});

export interface SignUpRequest {
  email: string;
  password: string;
}

export interface SignInRequest {
  email: string;
  password: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

export interface UserResponse {
  id: number;
  email: string;
}

export const signup = (data: SignUpRequest) =>
  API.post("/api/auth/signup", data);

export const signin = (data: SignInRequest) =>
  API.post<TokenResponse>("/api/auth/signin", data);

export const getMe = (token: string) =>
  API.get<UserResponse>("/api/me", {
    headers: { Authorization: `Bearer ${token}` },
  });

export const signout = () =>
  API.post("/api/auth/signout");