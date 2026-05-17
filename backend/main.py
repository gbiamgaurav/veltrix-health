from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from routers import (
    agents,
    appointments,
    business,
    conversations,
    faqs,
    notifications,
    portal,
    realtime,
    services,
    website,
    widget,
)

app = FastAPI(
    title="Healthcare AI Voice SaaS API",
    description="Backend API for the Healthcare AI Voice Agent SaaS platform",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:3000", "http://frontend:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────────────────────────

app.include_router(business.router,       prefix="/api/business",       tags=["Business"])
app.include_router(agents.router,         prefix="/api/agents",         tags=["Agents"])
app.include_router(appointments.router,   prefix="/api/appointments",   tags=["Appointments"])
app.include_router(conversations.router,  prefix="/api/conversations",  tags=["Conversations"])
app.include_router(services.router,       prefix="/api/services",       tags=["Services"])
app.include_router(faqs.router,           prefix="/api/faqs",           tags=["FAQs"])
app.include_router(widget.router,         prefix="/api/widget",         tags=["Widget"])
app.include_router(website.router,        prefix="/api/website",        tags=["Website"])
app.include_router(portal.router,         prefix="/api/portal",         tags=["Portal"])
app.include_router(notifications.router,  prefix="/api/notifications",  tags=["Notifications"])
app.include_router(realtime.router,       prefix="/api/realtime",       tags=["Realtime Voice"])


# ── Health ────────────────────────────────────────────────────────────────────

@app.get("/api/health", tags=["Health"])
def health():
    return {"status": "ok", "service": settings.app_name}
