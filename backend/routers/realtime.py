from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import RealtimeSessionRequest, RealtimeSessionResponse
from services.database import db_get, db_list
from services.openai_service import create_realtime_session
from core.security import get_optional_user

router = APIRouter()

_DEFAULT_SYSTEM_PROMPT = (
    "You are a helpful AI assistant for a healthcare clinic. "
    "You can help patients schedule appointments, answer questions about services, "
    "and provide general healthcare information. Always be empathetic and professional."
)


@router.post("/session", response_model=RealtimeSessionResponse)
async def create_session(
    payload: RealtimeSessionRequest,
    user: dict | None = Depends(get_optional_user),
):
    system_prompt = _DEFAULT_SYSTEM_PROMPT
    voice = "alloy"

    if payload.agent_id:
        agent = db_get("agents", payload.agent_id)
        if agent:
            system_prompt = agent.get("system_prompt") or _DEFAULT_SYSTEM_PROMPT
            voice = agent.get("voice", "alloy")

    session = create_realtime_session(system_prompt=system_prompt, voice=voice)
    return session


@router.post("/tools")
async def handle_tool_call(body: dict):
    """
    Receives tool call events from the OpenAI Realtime API (server-side relay).
    Add tool implementations here as needed.
    """
    tool_name = body.get("name")
    args = body.get("arguments", {})

    if tool_name == "check_availability":
        business_id = args.get("business_id")
        date = args.get("date")
        return {"available_slots": ["09:00", "10:00", "14:00", "15:00", "16:00"]}

    if tool_name == "book_appointment":
        return {"success": True, "appointment_id": "pending_confirmation", "message": "Appointment request received"}

    if tool_name == "get_services":
        business_id = args.get("business_id")
        services = db_list("services", {"business_id": business_id}) if business_id else []
        return {"services": services}

    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Unknown tool: {tool_name}")
