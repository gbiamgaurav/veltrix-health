from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import WebsiteConfig, WebsiteConfigCreate, WebsiteConfigUpdate, MessageResponse
from services.database import db_create, db_get, db_update, db_list
from core.security import get_current_user, get_optional_user

router = APIRouter()


@router.get("")
async def get_website(business_id: str, user: dict = Depends(get_current_user)):
    sites = db_list("websites", {"business_id": business_id})
    if not sites:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Website not found")
    return sites[0]


@router.post("", status_code=status.HTTP_201_CREATED)
async def save_website(payload: WebsiteConfigCreate, user: dict = Depends(get_current_user)):
    sites = db_list("websites", {"business_id": payload.business_id})
    if sites:
        return db_update("websites", sites[0]["id"], payload.model_dump())
    return db_create("websites", {**payload.model_dump(), "is_published": False})


@router.patch("", response_model=dict)
async def update_website(payload: WebsiteConfigUpdate, business_id: str, user: dict = Depends(get_current_user)):
    sites = db_list("websites", {"business_id": business_id})
    if not sites:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Website not found")
    return db_update("websites", sites[0]["id"], payload.model_dump(exclude_none=True))


@router.post("/publish", response_model=MessageResponse)
async def publish_website(body: dict, user: dict = Depends(get_current_user)):
    business_id = body.get("business_id")
    sites = db_list("websites", {"business_id": business_id})
    if not sites:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Website not found")
    db_update("websites", sites[0]["id"], {"is_published": True})
    return {"message": "Website published successfully"}


@router.get("/check-slug")
async def check_slug(slug: str, user: dict | None = Depends(get_optional_user)):
    all_sites = db_list("websites")
    taken = any(s.get("slug") == slug for s in all_sites)
    return {"slug": slug, "available": not taken}


@router.get("/by-slug/{slug}")
async def get_website_by_slug(slug: str):
    all_sites = db_list("websites")
    site = next((s for s in all_sites if s.get("slug") == slug and s.get("is_published")), None)
    if not site:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Site not found")
    return site
