from fastapi import FastAPI, HTTPException
import httpx
from app.services import llm

app = FastAPI()

@app.post("/submit-answer")
async def submit_answer(data: dict):
    answer = data.get("answer", "")
    try:
        return await llm.call_bedrock(answer)
    except httpx.TimeoutException:
        raise HTTPException(
            status_code=503,
            detail="AI service temporarily unavailable. Please retry."
        )