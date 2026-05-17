from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import PatientRegister, PatientLogin, MessageResponse
from services.database import db_create, db_list, db_update
from core.security import get_optional_user

router = APIRouter()


@router.get("/check-email")
async def check_email(email: str, business_id: str):
    patients = db_list("patients", {"email": email, "business_id": business_id})
    return {"exists": bool(patients)}


@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register_patient(payload: PatientRegister):
    existing = db_list("patients", {"email": payload.email, "business_id": payload.business_id})
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Patient already registered")
    patient = db_create("patients", payload.model_dump())
    return {"patient_id": patient["id"], "message": "Registered successfully"}


@router.post("/login")
async def portal_login(payload: PatientLogin):
    patients = db_list("patients", {"email": payload.email, "business_id": payload.business_id})
    if not patients:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
    patient = patients[0]
    # In production: generate a signed JWT for the patient session
    return {"patient_id": patient["id"], "name": patient.get("name"), "token": "dummy_patient_token"}


@router.get("/appointments")
async def get_patient_appointments(patient_email: str, business_id: str):
    from services.database import db_list as _list
    appts = _list("appointments", {"patient_email": patient_email, "business_id": business_id})
    return appts


@router.get("/payment-config")
async def get_payment_config(business_id: str):
    return {
        "business_id": business_id,
        "usdc_contract": "0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359",
        "chain_id": 137,
        "price_usdc": 1,
        "wallet": "0x0000000000000000000000000000000000000000",
    }


@router.post("/record-payment", response_model=MessageResponse)
async def record_payment(body: dict):
    # Record the on-chain payment transaction
    db_create("payments", {
        "business_id": body.get("business_id"),
        "patient_email": body.get("patient_email"),
        "tx_hash": body.get("tx_hash"),
        "amount_usdc": body.get("amount_usdc"),
    })
    return {"message": "Payment recorded"}
