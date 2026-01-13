"""
Web Interface for AI Counselor using FastAPI
"""
from fastapi import FastAPI, Request, HTTPException, Form, Depends
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
import uvicorn
import os
import json
import sys
from pathlib import Path
from typing import Optional
from pydantic import BaseModel

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from ai_counselor.counselor import AICounselor, create_counselor
from ai_counselor.config import CONVERSATION_MODES, WEB_HOST, WEB_PORT


# Initialize FastAPI app
app = FastAPI(
    title="AI Counselor - Mental Health Support",
    description="A safe, supportive space to talk and heal",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup templates and static files
BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=str(BASE_DIR / "interfaces" / "templates"))

# Mount static files
static_dir = BASE_DIR / "interfaces" / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# Add session middleware for authentication
app.add_middleware(SessionMiddleware, secret_key="ai-counselor-secret-key-change-in-production")

# Global counselor instances (per user)
counselors = {}


def get_counselor(user_id: str = None) -> AICounselor:
    """Get or create counselor instance for a user"""
    if user_id is None:
        user_id = "anonymous"

    if user_id not in counselors:
        counselors[user_id] = create_counselor(mode="supportive", user_id=user_id)
        # Load existing conversation for this user
        counselors[user_id].conversation.load_conversation()

    return counselors[user_id]


class ChatRequest(BaseModel):
    message: str
    mode: Optional[str] = None


class ModeRequest(BaseModel):
    mode: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main chat interface"""
    # Check if user is logged in
    user_id = request.session.get("user_id")
    if not user_id:
        return RedirectResponse(url="/login", status_code=303)

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "modes": CONVERSATION_MODES,
            "default_mode": "supportive",
            "user_id": user_id
        }
    )


@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Serve the login page"""
    return templates.TemplateResponse(
        "login.html",
        {"request": request}
    )


@app.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    """Serve the signup page"""
    return templates.TemplateResponse(
        "signup.html",
        {"request": request}
    )


@app.post("/api/login")
async def api_login(request: Request, username: str = Form(...), password: str = Form(...)):
    """Handle login"""
    from ai_counselor.user_manager import user_manager

    if user_manager.authenticate_user(username, password):
        request.session["user_id"] = username
        return JSONResponse({"success": True, "redirect": "/"})
    else:
        raise HTTPException(status_code=401, detail="Invalid username or password")


@app.post("/api/signup")
async def api_signup(request: Request, username: str = Form(...), email: str = Form(...), password: str = Form(...)):
    """Handle signup"""
    from ai_counselor.user_manager import user_manager

    if user_manager.user_exists(username):
        raise HTTPException(status_code=400, detail="Username already exists")

    if user_manager.register_user(username, email, password):
        return JSONResponse({"success": True, "redirect": "/login"})
    else:
        raise HTTPException(status_code=500, detail="Failed to create account")


@app.post("/api/logout")
async def api_logout(request: Request):
    """Handle logout"""
    request.session.clear()
    return JSONResponse({"success": True, "redirect": "/login"})


@app.get("/api/me")
async def api_me(request: Request):
    """Get current user info"""
    user_id = request.session.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return JSONResponse({"user_id": user_id})


@app.post("/api/chat")
async def chat(request: Request, body: ChatRequest):
    """Handle chat messages"""
    try:
        # Get user from session
        user_id = request.session.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Not authenticated")

        counselor_instance = get_counselor(user_id)

        # Change mode if specified
        if body.mode and body.mode in CONVERSATION_MODES:
            counselor_instance.change_mode(body.mode)

        # Get response
        response = counselor_instance.chat(body.message)

        # Save conversation
        counselor_instance.conversation.save_conversation()

        return JSONResponse({
            "response": response,
            "mode": counselor_instance.current_mode,
            "crisis_detected": counselor_instance.crisis_detected
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/mode")
async def change_mode(request: Request, body: ModeRequest):
    """Change conversation mode"""
    try:
        user_id = request.session.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Not authenticated")

        if body.mode not in CONVERSATION_MODES:
            raise HTTPException(status_code=400, detail=f"Invalid mode: {body.mode}")

        counselor_instance = get_counselor(user_id)
        counselor_instance.change_mode(body.mode)

        return JSONResponse({
            "success": True,
            "mode": body.mode,
            "mode_name": CONVERSATION_MODES[body.mode]["name"]
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/modes")
async def get_modes():
    """Get available conversation modes"""
    return JSONResponse({
        "modes": CONVERSATION_MODES
    })


@app.post("/api/clear")
async def clear_conversation(request: Request):
    """Clear conversation history"""
    try:
        user_id = request.session.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Not authenticated")

        counselor_instance = get_counselor(user_id)
        counselor_instance.clear_conversation()

        return JSONResponse({
            "success": True,
            "message": "Conversation cleared"
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/greet")
async def get_greeting(request: Request):
    """Get greeting message"""
    try:
        user_id = request.session.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Not authenticated")

        counselor_instance = get_counselor(user_id)
        greeting = counselor_instance.greet()

        # Save conversation
        counselor_instance.conversation.save_conversation()

        return JSONResponse({
            "greeting": greeting,
            "mode": counselor_instance.current_mode
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/crisis")
async def get_crisis_resources(request: Request):
    """Get crisis resources"""
    user_id = request.session.get("user_id")
    if not user_id:
        raise HTTPException(status_code=401, detail="Not authenticated")

    counselor_instance = get_counselor(user_id)
    return JSONResponse({
        "resources": counselor_instance.get_crisis_resources()
    })


@app.get("/api/summary")
async def get_summary(request: Request):
    """Get conversation summary"""
    try:
        user_id = request.session.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Not authenticated")

        counselor_instance = get_counselor(user_id)
        summary = counselor_instance.get_conversation_summary()

        return JSONResponse({
            "summary": summary
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/conversation")
async def get_conversation(request: Request):
    """Get conversation messages"""
    try:
        user_id = request.session.get("user_id")
        if not user_id:
            raise HTTPException(status_code=401, detail="Not authenticated")

        counselor_instance = get_counselor(user_id)
        messages = counselor_instance.conversation.get_history()

        return JSONResponse({
            "messages": messages
        })

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)}
    )


def run_web_server():
    """Run the web server"""
    print(f"\n🌐 Starting AI Counselor Web Interface...")
    print(f"📍 Open http://{WEB_HOST}:{WEB_PORT} in your browser\n")
    
    uvicorn.run(
        app,
        host=WEB_HOST,
        port=WEB_PORT,
        reload=False
    )


if __name__ == "__main__":
    run_web_server()

