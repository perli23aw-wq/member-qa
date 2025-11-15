from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import httpx
import asyncio 
import re
app = FastAPI(title="Member Question Answering API")
# Pydantic Model
class QuestionRequest(BaseModel):
    question: str
# Fetch Messages from API
async def fetch_messages() -> List[Dict[str, Any]]:
    url = "https://november7-730026606190.europe-west1.run.app/messages"
    async with httpx.AsyncClient(timeout=10) as client:
        # Retry up to 3 times
        for attempt in range(3):
            try:
                response = await client.get(url)
                if response.status_code == 200:
                    data = response.json()
                    # Real structure
                    if isinstance(data, dict) and "items" in data:
                        return data["items"]
                    if isinstance(data, list):
                        return data
                    raise HTTPException(
                        status_code=500,
                        detail="Unexpected API format"
                    )
                else:
                    # Non-200 status code
                    await asyncio.sleep(1)
            except httpx.RequestError:
                # Network issues
                await asyncio.sleep(1)
    # If all retries failed:
    raise HTTPException(
        status_code=502,
        detail="Remote message API is temporarily unavailable"
    )
# Extract member name from question
def find_member(question: str, messages: List[Dict]) -> Optional[str]:
    question_lower = question.lower()
    unique_members = {m.get("user_name") for m in messages if m.get("user_name")}
    for member in unique_members:
        if member.lower() in question_lower:
            return member
    return None
# Extract meaningful answers
def extract_answer(question: str, member: str, messages: List[Dict]) -> str:
    if not member:
        return "I could not identify which member the question is about."
    # Filter all messages belonging to that member
    user_messages = [m for m in messages if m.get("user_name") == member]
    if not user_messages:
        return f"No messages found for {member}."
    question_lower = question.lower()
    if "trip" in question_lower or "travel" in question_lower or "flight" in question_lower:
        for m in user_messages:
            if any(x in m["message"].lower() for x in ["trip", "travel", "flight", "visit"]):
                return f"{member}'s travel-related message: {m['message']}"

        return f"I found messages for {member}, but none mention a trip."
#Restaurant Questions
    if "restaurant" in question_lower or "dinner" in question_lower or "table" in question_lower:
        for m in user_messages:
            if any(x in m["message"].lower() for x in ["dinner", "table", "restaurant", "reservation"]):
                return f"{member}'s dining message: {m['message']}"

        return f"I found messages for {member}, but none mention restaurants."
#Car / Vehicle Questions 
    if "car" in question_lower or "vehicle" in question_lower:
        for m in user_messages:
            if "car" in m["message"].lower():
                return f"{member}'s car-related message: {m['message']}"

        return f"No car-related information found for {member}."
 # General fallback search
    for m in user_messages:
        msg = m.get("message", "").lower()
        if any(word in msg for word in question_lower.split()):
            return f"{member}'s related message: {m['message']}"
 # If absolutely no match
    return f"I found messages for {member}, but none directly answer that question."
# ASK ENDPOINT
@app.post("/ask")
async def ask_question(req: QuestionRequest):
    # Fetch messages from public API
    messages = await fetch_messages()
    # Identify member
    member = find_member(req.question, messages)
    # Extract final answer
    answer = extract_answer(req.question, member, messages)
    return {"answer": answer}
# Health Check
@app.get("/healthz")
async def health():
    return {"status": "ok"}

