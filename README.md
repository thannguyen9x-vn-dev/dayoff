# DayOff

A time-off request tool for learning Django REST Framework + Vue 3.

## Stack

| Layer | Tech |
|---|---|
| Backend | Django 4.2 + Django REST Framework |
| Auth | JWT via `djangorestframework-simplejwt` |
| Frontend | Vue 3 + Vite + Pinia + Vue Router |
| HTTP client | Axios (with auto token refresh) |
| Database | SQLite (dev) → swap to PostgreSQL for prod |

## Project Structure

```
dayoff/
├── backend/          # Django project
│   ├── config/       # Settings, root URLs
│   ├── users/        # Custom User model, auth endpoints
│   ├── leaves/       # LeaveRequest & LeaveBalance
│   ├── manage.py
│   └── requirements.txt
└── frontend/         # Vue 3 + Vite app
    └── src/
        ├── api/      # Axios instance with JWT interceptor
        ├── stores/   # Pinia: auth store
        ├── router/   # Vue Router with auth guard
        └── views/    # LoginView, DashboardView, LeaveRequestView
```

## API Endpoints

| Method | URL | Auth | Description |
|---|---|---|---|
| POST | `/api/auth/register/` | Public | Register new user |
| POST | `/api/auth/login/` | Public | Get JWT token pair |
| POST | `/api/auth/refresh/` | Public | Refresh access token |
| GET/PUT | `/api/auth/me/` | Any | Own profile |
| GET | `/api/auth/users/` | Manager | Team member list |
| GET/POST | `/api/leaves/` | Any | List / create leave requests |
| GET/DELETE | `/api/leaves/:id/` | Any | Get / cancel a request |
| PATCH | `/api/leaves/:id/review/` | Manager | Approve or reject |
| GET | `/api/leaves/balance/` | Any | Own leave balance |

## Run locally

**Backend**
```bash
cd backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

Frontend runs on http://localhost:5173, backend on http://localhost:8000.
