from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import httpx

router = APIRouter()

MODEL_SERVER_URL = os.environ.get("MODEL_SERVER_URL", "http://100.104.15.57:9000")
MODEL_API_KEY = os.environ.get("MODEL_API_KEY", "super_secure_key_987654")

class ChatRequest(BaseModel):
    message: str

class CodeRequest(BaseModel):
    prompt: str

@router.post("/chat")
async def chat_forward(req: ChatRequest):
    async with httpx.AsyncClient(timeout=60) as client:
        try:
            resp = await client.post(f"{MODEL_SERVER_URL}/api/chat", json=req.dict(), headers={"x-api-key": MODEL_API_KEY})
            return resp.json()
        except Exception as e:
            raise HTTPException(status_code=502, detail=str(e))

@router.post("/code")
async def code_forward(req: CodeRequest):
    async with httpx.AsyncClient(timeout=120) as client:
        try:
            resp = await client.post(f"{MODEL_SERVER_URL}/api/code", json=req.dict(), headers={"x-api-key": MODEL_API_KEY})
            return resp.json()
        except Exception as e:
            raise HTTPException(status_code=502, detail=str(e))
