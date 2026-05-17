from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import FAQ, FAQCreate, FAQUpdate, MessageResponse
from services.database import db_create, db_get, db_update, db_delete, db_list
from core.security import get_current_user

router = APIRouter()


@router.get("", response_model=list[FAQ])
async def list_faqs(business_id: str, user: dict = Depends(get_current_user)):
    return db_list("faqs", {"business_id": business_id})


@router.post("", response_model=FAQ, status_code=status.HTTP_201_CREATED)
async def create_faq(payload: FAQCreate, user: dict = Depends(get_current_user)):
    return db_create("faqs", payload.model_dump())


@router.put("/{faq_id}", response_model=FAQ)
async def update_faq(faq_id: str, payload: FAQUpdate, user: dict = Depends(get_current_user)):
    faq = db_update("faqs", faq_id, payload.model_dump(exclude_none=True))
    if not faq:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="FAQ not found")
    return faq


@router.delete("/{faq_id}", response_model=MessageResponse)
async def delete_faq(faq_id: str, user: dict = Depends(get_current_user)):
    if not db_delete("faqs", faq_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="FAQ not found")
    return {"message": "FAQ deleted"}
