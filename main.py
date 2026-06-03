import os
from fastapi import FastAPI, Request, Header, HTTPException
import httpx

app = FastAPI()

# You will add these in Render settings later
MY_SECRET_KEY = os.getenv("MY_SECRET_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

@app.post("/v1/chat/completions")
async def chat(request: Request):
    # Get the incoming key
    auth_header = request.headers.get("Authorization")
    if auth_header != f"Bearer {MY_SECRET_KEY}":
        raise HTTPException(status_code=401, detail="Unauthorized")

    # Forward to Groq
    data = await request.json()
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            json=data,
            headers={"Authorization": f"Bearer {GROQ_API_KEY}"}
        )
    return response.json()
