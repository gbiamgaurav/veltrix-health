from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import Appointment, AppointmentCreate, AppointmentUpdate, MessageResponse
from services.database import db_create, db_get, db_update, db_delete, db_list
from services.email_service import send_appointment_confirmation, send_appointment_status_update
from core.security import get_current_user

router = APIRouter()


@router.get("", response_model=list[Appointment])
async def list_appointments(business_id: str, user: dict = Depends(get_current_user)):
    return db_list("appointments", {"business_id": business_id})


@router.post("", response_model=Appointment, status_code=status.HTTP_201_CREATED)
async def create_appointment(payload: AppointmentCreate, user: dict = Depends(get_current_user)):
    record = db_create("appointments", payload.model_dump())
    send_appointment_confirmation(
        payload.patient_email,
        payload.patient_name,
        {"scheduled_at": str(payload.scheduled_at)},
    )
    return record


@router.get("/{appointment_id}", response_model=Appointment)
async def get_appointment(appointment_id: str, user: dict = Depends(get_current_user)):
    appt = db_get("appointments", appointment_id)
    if not appt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")
    return appt


@router.patch("/{appointment_id}", response_model=Appointment)
async def update_appointment(
    appointment_id: str,
    payload: AppointmentUpdate,
    user: dict = Depends(get_current_user),
):
    appt = db_get("appointments", appointment_id)
    if not appt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")
    updated = db_update("appointments", appointment_id, payload.model_dump(exclude_none=True))
    if payload.status:
        send_appointment_status_update(
            appt["patient_email"],
            appt["patient_name"],
            payload.status,
            {"scheduled_at": str(appt.get("scheduled_at", ""))},
        )
    return updated


@router.post("/{appointment_id}/confirm", response_model=Appointment)
async def confirm_appointment(appointment_id: str, user: dict = Depends(get_current_user)):
    appt = db_get("appointments", appointment_id)
    if not appt:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")
    return db_update("appointments", appointment_id, {"status": "confirmed"})


@router.delete("/{appointment_id}", response_model=MessageResponse)
async def delete_appointment(appointment_id: str, user: dict = Depends(get_current_user)):
    if not db_delete("appointments", appointment_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Appointment not found")
    return {"message": "Appointment deleted"}
