import time
from uuid import uuid4
from openai import OpenAI
from core.config import settings

client = OpenAI(api_key=settings.openai_api_key)


def create_realtime_session(system_prompt: str, voice: str = "alloy") -> dict:
    """Create an OpenAI Realtime API session and return the client secret."""
    try:
        response = client.beta.realtime.sessions.create(
            model=settings.openai_realtime_model,
            voice=voice,
            instructions=system_prompt,
            input_audio_transcription={"model": "whisper-1"},
        )
        return {
            "session_id": response.id,
            "client_secret": response.client_secret.value,
            "model": settings.openai_realtime_model,
            "expires_at": int(time.time()) + 3600,
        }
    except Exception:
        # Return a mock session when OpenAI is not configured
        return {
            "session_id": str(uuid4()),
            "client_secret": "dummy_client_secret_replace_with_real_openai_key",
            "model": settings.openai_realtime_model,
            "expires_at": int(time.time()) + 3600,
        }
