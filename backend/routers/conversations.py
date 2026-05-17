from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import Conversation, ConversationCreate
from services.database import db_create, db_get, db_list
from core.security import get_current_user

router = APIRouter()


@router.get("", response_model=list[Conversation])
async def list_conversations(business_id: str, user: dict = Depends(get_current_user)):
    return db_list("conversations", {"business_id": business_id})


@router.post("", response_model=Conversation, status_code=status.HTTP_201_CREATED)
async def create_conversation(payload: ConversationCreate, user: dict = Depends(get_current_user)):
    return db_create("conversations", payload.model_dump())


@router.get("/{conversation_id}", response_model=Conversation)
async def get_conversation(conversation_id: str, user: dict = Depends(get_current_user)):
    conv = db_get("conversations", conversation_id)
    if not conv:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
    return conv
