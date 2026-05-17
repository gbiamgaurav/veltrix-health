from fastapi import APIRouter, Depends
from models.schemas import NotificationSettings, MessageResponse
from services.database import db_list, db_create, db_update
from core.security import get_current_user

router = APIRouter()


@router.get("", response_model=NotificationSettings)
async def get_notification_settings(business_id: str, user: dict = Depends(get_current_user)):
    configs = db_list("notifications", {"business_id": business_id})
    if configs:
        return configs[0]
    return NotificationSettings(business_id=business_id).model_dump()


@router.put("", response_model=NotificationSettings)
async def save_notification_settings(
    payload: NotificationSettings, user: dict = Depends(get_current_user)
):
    configs = db_list("notifications", {"business_id": payload.business_id})
    if configs:
        return db_update("notifications", configs[0]["id"], payload.model_dump())
    return db_create("notifications", payload.model_dump())
