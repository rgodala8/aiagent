#!/usr/bin/env python3
"""
FastAPI server for deploying the AI Agent as a web service
Run: uvicorn api_server:app --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn
from agent import chat

app = FastAPI(
    title="AI Agent API",
    description="AI Agent with email and voice call capabilities",
    version="1.0.0"
)

# Enable CORS for web frontends
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    conversation_id: Optional[str] = None
    status: str = "success"

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "status": "online",
        "service": "AI Agent API",
        "version": "1.0.0",
        "endpoints": {
            "chat": "/chat",
            "health": "/health",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health():
    """Health check"""
    return {"status": "healthy"}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Chat with the AI agent
    
    Example:
    ```json
    {
        "message": "Send an email to test@example.com with subject 'Hello'"
    }
    ```
    """
    try:
        response = chat(request.message)
        return ChatResponse(
            response=str(response),
            conversation_id=request.conversation_id,
            status="success"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing request: {str(e)}"
        )

@app.get("/tools")
async def list_tools():
    """List available tools"""
    return {
        "tools": [
            {
                "name": "send_email",
                "description": "Send an email through Arcade Gmail",
                "parameters": ["to", "subject", "body"]
            },
            {
                "name": "make_voice_call",
                "description": "Place a phone call using Vapi",
                "parameters": ["phone", "script"]
            }
        ]
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

