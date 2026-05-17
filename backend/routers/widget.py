from fastapi import APIRouter, Depends
from datetime import date, timedelta
from models.schemas import WidgetConfig, SlotResponse, MessageResponse
from services.database import db_list, db_create, db_update
from core.security import get_optional_user, get_current_user

router = APIRouter()

_DEFAULT_SLOTS = ["09:00", "09:30", "10:00", "10:30", "11:00", "14:00", "14:30", "15:00", "15:30", "16:00"]


@router.get("/config")
async def get_widget_config(business_id: str, user: dict | None = Depends(get_optional_user)):
    configs = db_list("widgets", {"business_id": business_id})
    if configs:
        return configs[0]
    return WidgetConfig(business_id=business_id).model_dump()


@router.post("/config", response_model=WidgetConfig)
async def save_widget_config(payload: WidgetConfig, user: dict = Depends(get_current_user)):
    configs = db_list("widgets", {"business_id": payload.business_id})
    if configs:
        return db_update("widgets", configs[0]["id"], payload.model_dump())
    return db_create("widgets", payload.model_dump())


@router.get("/slots", response_model=SlotResponse)
async def get_available_slots(
    business_id: str,
    date: str | None = None,
    user: dict | None = Depends(get_optional_user),
):
    slot_date = date or str(date.today() + timedelta(days=1))
    return {"date": slot_date, "slots": _DEFAULT_SLOTS}
