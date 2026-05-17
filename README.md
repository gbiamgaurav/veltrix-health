# Veltrix Health

> AI Voice Agents for Healthcare — automate patient intake, scheduling, triage, and follow-ups 24/7.

Veltrix Health is a full-stack SaaS platform that lets clinics and healthcare businesses deploy real-time AI voice agents. It ships with a Next.js dashboard, a FastAPI backend, Supabase for auth and data, OpenAI Realtime API for live voice conversations, and Docker Compose for one-command local development.

---

## Features

- **Real-time voice agents** — low-latency patient conversations powered by OpenAI Realtime API (`gpt-4o-realtime`)
- **Appointment scheduling** — agents book, reschedule, and confirm appointments automatically
- **Patient management** — intake forms, records, follow-up reminders
- **Multi-practice support** — manage unlimited clinics, each with its own agent and public-facing website
- **Embeddable widget** — drop a `<script>` tag on any site to activate voice chat
- **Analytics dashboard** — call volume, conversion, and scheduling metrics
- **FAQ & knowledge base** — per-practice custom responses for common questions
- **Email notifications** — powered by Resend

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 14 (App Router), Tailwind CSS, Zustand, React Query |
| Backend | FastAPI (Python), Uvicorn |
| Database & Auth | Supabase (Postgres + Row-Level Security) |
| AI / Voice | OpenAI Realtime API (`gpt-4o-realtime-preview`) |
| Email | Resend |
| Infrastructure | Docker, Docker Compose |

---

## Project Structure

```
veltrix/
├── backend/                  # FastAPI application
│   ├── core/                 # Config, security helpers
│   ├── models/               # Pydantic schemas
│   ├── routers/              # API route handlers
│   │   ├── agents.py
│   │   ├── appointments.py
│   │   ├── conversations.py
│   │   ├── realtime.py       # WebSocket voice session
│   │   ├── services.py
│   │   ├── website.py
│   │   └── widget.py
│   ├── services/             # Business logic (DB, OpenAI, email)
│   ├── main.py
│   └── requirements.txt
│
├── frontend/                 # Next.js application
│   ├── src/
│   │   ├── app/              # App Router pages & layouts
│   │   │   ├── (auth)/       # Login / signup
│   │   │   └── dashboard/    # Protected dashboard
│   │   ├── components/       # Shared UI components
│   │   ├── lib/              # API client, Supabase helpers
│   │   ├── store/            # Zustand global state
│   │   └── hooks/            # Custom React hooks
│   ├── supabase/
│   │   └── schema.sql        # Database schema
│   └── package.json
│
└── docker-compose.yml        # Orchestrates backend + frontend
```

---

## Getting Started

### Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (recommended)
- **or** Node.js 20+ and Python 3.11+ for running services individually

### 1. Clone the repo

```bash
git clone https://github.com/<your-org>/veltrix.git
cd veltrix
```

### 2. Configure environment variables

Copy the example files and fill in your real credentials:

```bash
cp backend/.env.example backend/.env
cp frontend/.env.local.example frontend/.env.local
```

See the [Environment Variables](#environment-variables) section for what each key does.

### 3. Run with Docker Compose

```bash
docker compose up --build
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API docs (Swagger) | http://localhost:8000/docs |

### 4. Run without Docker (optional)

**Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

---

## Environment Variables

### `backend/.env`

| Variable | Description |
|----------|-------------|
| `SUPABASE_URL` | Your Supabase project URL |
| `SUPABASE_ANON_KEY` | Supabase anonymous key |
| `SUPABASE_SERVICE_ROLE_KEY` | Supabase service-role key (backend only) |
| `OPENAI_API_KEY` | OpenAI API key with Realtime API access |
| `OPENAI_REALTIME_MODEL` | Model to use, e.g. `gpt-4o-realtime-preview-2024-12-17` |
| `RESEND_API_KEY` | Resend API key for transactional email |
| `RESEND_FROM_EMAIL` | Verified sender address |
| `FRONTEND_URL` | Used for CORS — `http://localhost:3000` locally |
| `APP_NAME` | Display name used in emails — `Veltrix Health` |

### `frontend/.env.local`

| Variable | Description |
|----------|-------------|
| `NEXT_PUBLIC_SUPABASE_URL` | Same Supabase project URL |
| `NEXT_PUBLIC_SUPABASE_ANON_KEY` | Supabase anonymous key |
| `API_URL` | Backend base URL for server-side API proxy (default: `http://localhost:8000`) |
| `NEXT_PUBLIC_APP_URL` | Public frontend URL |
| `NEXT_PUBLIC_ENABLE_VOICE` | Set to `true` to enable the voice widget |

---

## Database Setup

Run the schema against your Supabase project once:

```bash
psql "$SUPABASE_DB_URL" < frontend/supabase/schema.sql
```

Or paste the contents of [frontend/supabase/schema.sql](frontend/supabase/schema.sql) into the Supabase SQL editor.

---

## API Reference

Full interactive documentation is available at `http://localhost:8000/docs` when the backend is running.

Key endpoint groups:

| Prefix | Description |
|--------|-------------|
| `/api/agents` | Create and manage AI voice agents |
| `/api/appointments` | Booking, rescheduling, cancellations |
| `/api/conversations` | Call history and transcripts |
| `/api/realtime` | WebSocket endpoint for live voice sessions |
| `/api/services` | Practice services catalogue |
| `/api/website` | Public-facing clinic website builder |
| `/api/widget` | Embeddable voice widget config |
| `/api/health` | Health check |

---

## Deployment

The project is container-ready. Any platform that supports Docker works:

- **Railway / Render** — push to GitHub, connect repo, set env vars, deploy
- **DigitalOcean App Platform** — point at the `docker-compose.yml`
- **AWS / GCP / Azure** — build images, push to a container registry, deploy to ECS / Cloud Run / AKS

Ensure the following environment variables are set in your production environment and that `FRONTEND_URL` / `NEXT_PUBLIC_APP_URL` are updated to your production domain.

---

## Contributing

1. Fork the repo
2. Create a feature branch: `git checkout -b feat/your-feature`
3. Commit your changes: `git commit -m "feat: add your feature"`
4. Push and open a pull request

---

## License

MIT — see [LICENSE](LICENSE) for details.

---

*Built with Next.js, FastAPI, Supabase, and OpenAI Realtime API.*
