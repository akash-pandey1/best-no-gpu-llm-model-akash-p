"""
main.py - FastAPI Backend Server
This file creates the API endpoints that your frontend calls
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .model import get_model
import uvicorn

# ============================================================================
# 1. CREATE FASTAPI APP
# ============================================================================

app = FastAPI(
    title="Local Ollama Chatbot API",
    description="Chat with Ollama models running locally",
    version="1.0"
)

# ============================================================================
# 2. ALLOW FRONTEND TO TALK TO BACKEND (CORS)
# ============================================================================
# CORS = Cross-Origin Resource Sharing
# Without this, your frontend (port 3000) can't talk to backend (port 8000)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",      # Next.js frontend
        "http://127.0.0.1:3000",      # Alternative localhost
    ],
    allow_credentials=True,
    allow_methods=["*"],              # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],              # Allow all headers
)

# ============================================================================
# 3. DEFINE REQUEST & RESPONSE MODELS (Data Validation)
# ============================================================================
# These ensure the frontend sends the right data format

class ChatRequest(BaseModel):
    """What the frontend sends to the backend"""
    message: str  # The user's message


class ChatResponse(BaseModel):
    """What the backend sends back to the frontend"""
    response: str  # The model's response
    success: bool  # Whether it succeeded


# ============================================================================
# 4. STARTUP EVENT - Load Model When Server Starts
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """
    This runs once when the server starts
    It loads the Ollama model into memory
    """
    print("🚀 Starting FastAPI server...")
    get_model()  # Load the model
    print("✅ Server ready! Waiting for requests...")


# ============================================================================
# 5. HEALTH CHECK ENDPOINT
# ============================================================================

@app.get("/health")
async def health():
    """
    Simple endpoint to check if server is running
    
    Usage:
    GET http://localhost:8000/health
    
    Returns:
    {"status": "ok", "model": "mistral"}
    """
    return {
        "status": "ok",
        "model": "Ollama (Mistral or other)"
    }


# ============================================================================
# 6. MAIN CHAT ENDPOINT
# ============================================================================

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint - frontend sends user message here
    
    Usage:
    POST http://localhost:8000/chat
    Content-Type: application/json
    Body: {"message": "Hello, how are you?"}
    
    Returns:
    {"response": "I'm doing well...", "success": true}
    """
    try:
        # ✅ Step 1: Validate input
        if not request.message or len(request.message.strip()) == 0:
            raise HTTPException(
                status_code=400,
                detail="Message cannot be empty"
            )
        
        # ✅ Step 2: Get the model
        model = get_model()
        
        # ✅ Step 3: Generate response from Ollama
        print(f"📝 User message: {request.message}")
        response = model.generate_response(request.message)
        print(f"🤖 Model response: {response[:50]}...")
        
        # ✅ Step 4: Return response
        return ChatResponse(
            response=response,
            success=True
        )
    
    except Exception as e:
        print(f"❌ Error in /chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ============================================================================
# 7. RUN THE SERVER
# ============================================================================

if __name__ == "__main__":
    # Run with: python main.py
    # Or: uvicorn main:app --reload (for development with auto-reload)
    
    uvicorn.run(
        app,
        host="0.0.0.0",    # Listen on all network interfaces
        port=8000,         # Port number
        reload=False       # Set to True for development (auto-reload on file changes)
    )
