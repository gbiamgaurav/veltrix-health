from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import Business, BusinessCreate, BusinessUpdate, MessageResponse
from services.database import db_create, db_get, db_update, db_list
from core.security import get_current_user

router = APIRouter()


@router.get("/me", response_model=Business)
async def get_my_business(user: dict = Depends(get_current_user)):
    businesses = db_list("businesses", {"owner_id": user["id"]})
    if not businesses:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Business not found")
    return businesses[0]


@router.post("", response_model=Business, status_code=status.HTTP_201_CREATED)
async def create_business(payload: BusinessCreate, user: dict = Depends(get_current_user)):
    return db_create("businesses", {**payload.model_dump(), "owner_id": user["id"]})


@router.put("/me", response_model=Business)
async def update_business(payload: BusinessUpdate, user: dict = Depends(get_current_user)):
    businesses = db_list("businesses", {"owner_id": user["id"]})
    if not businesses:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Business not found")
    updated = db_update("businesses", businesses[0]["id"], payload.model_dump(exclude_none=True))
    return updated
