import axios from "axios";

// point to the backend server
const API = axios.create({
  baseURL: "http://localhost:8080",
});

// Request/response types 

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

// API call functions

export const signup = (data: SignUpRequest) =>
  API.post("/api/auth/signup", data);

export const signin = (data: SignInRequest) =>
  API.post<TokenResponse>("/api/auth/signin", data);

// Attach JWT in Authorization header for protected endpoint

export const getMe = (token: string) =>
  API.get<UserResponse>("/api/me", {
    headers: { Authorization: `Bearer ${token}` },
  });

export const signout = () =>
  API.post("/api/auth/signout");