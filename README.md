# Auth App

Minimal authentication app — FastAPI + React (TypeScript).

## Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8080 --reload
```

API docs at `http://localhost:8080/docs`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

App runs at `http://localhost:5173`

### Environment (optional)

Copy `.env.example` and set your own `SECRET_KEY`. Falls back to a default if not set.

## API Endpoints

| Method | Endpoint             | Description         | Auth     |
|--------|----------------------|---------------------|----------|
| POST   | `/api/auth/signup`   | Create account      | No       |
| POST   | `/api/auth/signin`   | Login, returns JWT  | No       |
| GET    | `/api/me`            | Current user info   | Required |
| POST   | `/api/auth/signout`  | Logout              | No       |

## Stack

- **Backend**: Python 3.11, FastAPI, SQLAlchemy, SQLite, JWT + bcrypt
- **Frontend**: React 19, TypeScript, Vite, Axios