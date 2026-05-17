from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import MedicalService, MedicalServiceCreate, MedicalServiceUpdate, MessageResponse
from services.database import db_create, db_get, db_update, db_delete, db_list
from core.security import get_current_user

router = APIRouter()


@router.get("", response_model=list[MedicalService])
async def list_services(business_id: str, user: dict = Depends(get_current_user)):
    return db_list("services", {"business_id": business_id})


@router.post("", response_model=MedicalService, status_code=status.HTTP_201_CREATED)
async def create_service(payload: MedicalServiceCreate, user: dict = Depends(get_current_user)):
    return db_create("services", payload.model_dump())


@router.get("/{service_id}", response_model=MedicalService)
async def get_service(service_id: str, user: dict = Depends(get_current_user)):
    svc = db_get("services", service_id)
    if not svc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Service not found")
    return svc


@router.put("/{service_id}", response_model=MedicalService)
async def update_service(
    service_id: str, payload: MedicalServiceUpdate, user: dict = Depends(get_current_user)
):
    svc = db_update("services", service_id, payload.model_dump(exclude_none=True))
    if not svc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Service not found")
    return svc


@router.delete("/{service_id}", response_model=MessageResponse)
async def delete_service(service_id: str, user: dict = Depends(get_current_user)):
    if not db_delete("services", service_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Service not found")
    return {"message": "Service deleted"}
