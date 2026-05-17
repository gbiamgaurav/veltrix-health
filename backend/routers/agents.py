from fastapi import APIRouter, Depends, HTTPException, status
from models.schemas import Agent, AgentCreate, AgentUpdate, MessageResponse
from services.database import db_create, db_get, db_update, db_delete, db_list
from core.security import get_current_user

router = APIRouter()


@router.get("", response_model=list[Agent])
async def list_agents(business_id: str, user: dict = Depends(get_current_user)):
    return db_list("agents", {"business_id": business_id})


@router.post("", response_model=Agent, status_code=status.HTTP_201_CREATED)
async def create_agent(payload: AgentCreate, user: dict = Depends(get_current_user)):
    return db_create("agents", payload.model_dump())


@router.get("/{agent_id}", response_model=Agent)
async def get_agent(agent_id: str, user: dict = Depends(get_current_user)):
    agent = db_get("agents", agent_id)
    if not agent:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agent not found")
    return agent


@router.put("/{agent_id}", response_model=Agent)
async def update_agent(agent_id: str, payload: AgentUpdate, user: dict = Depends(get_current_user)):
    agent = db_update("agents", agent_id, payload.model_dump(exclude_none=True))
    if not agent:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agent not found")
    return agent


@router.delete("/{agent_id}", response_model=MessageResponse)
async def delete_agent(agent_id: str, user: dict = Depends(get_current_user)):
    if not db_delete("agents", agent_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Agent not found")
    return {"message": "Agent deleted"}
