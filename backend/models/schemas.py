from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Any
from enum import Enum


# ── Enums ─────────────────────────────────────────────────────────────────────

class AppointmentStatus(str, Enum):
    pending = "pending"
    confirmed = "confirmed"
    cancelled = "cancelled"
    completed = "completed"
    rescheduled = "rescheduled"


class AgentVoice(str, Enum):
    alloy = "alloy"
    echo = "echo"
    shimmer = "shimmer"
    nova = "nova"
    onyx = "onyx"
    fable = "fable"


class WebsiteTemplate(str, Enum):
    serenity = "serenity"
    pulse = "pulse"
    clarity = "clarity"


# ── Business ──────────────────────────────────────────────────────────────────

class BusinessCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None


class BusinessUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None


class Business(BusinessCreate):
    id: str
    owner_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── Agent ─────────────────────────────────────────────────────────────────────

class AgentCreate(BaseModel):
    business_id: str
    name: str
    voice: AgentVoice = AgentVoice.alloy
    system_prompt: Optional[str] = None
    greeting: Optional[str] = None
    is_active: bool = True


class AgentUpdate(BaseModel):
    name: Optional[str] = None
    voice: Optional[AgentVoice] = None
    system_prompt: Optional[str] = None
    greeting: Optional[str] = None
    is_active: Optional[bool] = None


class Agent(AgentCreate):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── Appointment ───────────────────────────────────────────────────────────────

class AppointmentCreate(BaseModel):
    business_id: str
    patient_name: str
    patient_email: str
    patient_phone: Optional[str] = None
    service_id: Optional[str] = None
    notes: Optional[str] = None
    scheduled_at: datetime


class AppointmentUpdate(BaseModel):
    status: Optional[AppointmentStatus] = None
    scheduled_at: Optional[datetime] = None
    notes: Optional[str] = None


class Appointment(AppointmentCreate):
    id: str
    status: AppointmentStatus = AppointmentStatus.pending
    created_at: datetime

    class Config:
        from_attributes = True


# ── Conversation ──────────────────────────────────────────────────────────────

class ConversationCreate(BaseModel):
    business_id: str
    agent_id: Optional[str] = None
    patient_name: Optional[str] = None
    transcript: Optional[list[Any]] = None
    duration_seconds: Optional[int] = None


class Conversation(ConversationCreate):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── Service (medical) ─────────────────────────────────────────────────────────

class MedicalServiceCreate(BaseModel):
    business_id: str
    name: str
    description: Optional[str] = None
    duration_minutes: int = 30
    price: Optional[float] = None


class MedicalServiceUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    duration_minutes: Optional[int] = None
    price: Optional[float] = None


class MedicalService(MedicalServiceCreate):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── FAQ ───────────────────────────────────────────────────────────────────────

class FAQCreate(BaseModel):
    business_id: str
    question: str
    answer: str


class FAQUpdate(BaseModel):
    question: Optional[str] = None
    answer: Optional[str] = None


class FAQ(FAQCreate):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── Widget ────────────────────────────────────────────────────────────────────

class WidgetConfig(BaseModel):
    business_id: str
    theme_color: str = "#2563EB"
    position: str = "bottom-right"
    greeting: str = "Hello! How can I help you today?"
    agent_name: str = "AI Assistant"
    is_active: bool = True


# ── Notification ──────────────────────────────────────────────────────────────

class NotificationSettings(BaseModel):
    business_id: str
    email_on_new_appointment: bool = True
    email_on_cancellation: bool = True
    email_on_confirmation: bool = True
    sms_enabled: bool = False


# ── Realtime ──────────────────────────────────────────────────────────────────

class RealtimeSessionRequest(BaseModel):
    business_id: str
    agent_id: Optional[str] = None


class RealtimeSessionResponse(BaseModel):
    session_id: str
    client_secret: str
    model: str
    expires_at: int


# ── Portal ────────────────────────────────────────────────────────────────────

class PatientRegister(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    business_id: str


class PatientLogin(BaseModel):
    email: str
    business_id: str


# ── Website ───────────────────────────────────────────────────────────────────

class WebsiteConfigCreate(BaseModel):
    business_id: str
    template: WebsiteTemplate = WebsiteTemplate.serenity
    slug: str
    title: Optional[str] = None
    description: Optional[str] = None
    hero_image: Optional[str] = None
    content: Optional[dict[str, Any]] = None


class WebsiteConfigUpdate(BaseModel):
    template: Optional[WebsiteTemplate] = None
    slug: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    hero_image: Optional[str] = None
    content: Optional[dict[str, Any]] = None
    is_published: Optional[bool] = None


class WebsiteConfig(WebsiteConfigCreate):
    id: str
    is_published: bool = False
    created_at: datetime

    class Config:
        from_attributes = True


# ── Generic ───────────────────────────────────────────────────────────────────

class MessageResponse(BaseModel):
    message: str


class SlotResponse(BaseModel):
    date: str
    slots: list[str]
