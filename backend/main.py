import logging

from contextlib import closing
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field

from backend.auth import (
    init_db,
    register_user,
    login_user,
    get_connection,
    is_admin
)

from backend.security import (
    create_access_token,
    verify_access_token
)

from backend.agents import run_agent
from backend.memory import ConversationMemory


app = FastAPI(
    title="NexaMind AI",
    description="Intelligent Enterprise Knowledge Assistant",
    version="1.0.0"
)

logger = logging.getLogger(__name__)

init_db()

security = HTTPBearer(auto_error=False)

conversation_memories = {}


# Request models

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=5000
    )


# Authentication dependency

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    payload = verify_access_token(
        credentials.credentials
    )

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    with closing(get_connection()) as conn:
        user = conn.execute(
            """
            SELECT id, username, email, role
            FROM users
            WHERE id = ?
            """,
            (payload["sub"],)
        ).fetchone()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return dict(user)


# Admin authorization

def require_admin(
    user: dict = Depends(get_current_user)
):

    if not is_admin(user):
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return user


# Home endpoint

@app.get("/")
def home():

    return {
        "message": "Welcome to NexaMind AI",
        "status": "Running",
        "version": "1.0.0"
    }


# Employee registration

@app.post("/register", status_code=201)
def register(request: RegisterRequest):

    success, message = register_user(
        request.username,
        request.email,
        request.password
    )

    if not success:
        raise HTTPException(
            status_code=400,
            detail=message
        )

    return {
        "message": message
    }


# User login

@app.post("/login")
def login(request: LoginRequest):

    user = login_user(
        request.username,
        request.password
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_access_token(user)

    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer",
        "user": user
    }


# Current user profile

@app.get("/me")
def profile(
    user: dict = Depends(get_current_user)
):

    return user


# AI chatbot

@app.post("/chat")
def chat(
    request: ChatRequest,
    user: dict = Depends(get_current_user)
):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    user_id = user["id"]

    if user_id not in conversation_memories:
        conversation_memories[user_id] = (
            ConversationMemory()
        )

    memory = conversation_memories[user_id]

    try:
        result = run_agent(question, memory)

        return {
            "question": question,
            "intent": result["intent"],
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception:
        logger.exception("Chat processing failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process the question"
        )


# Clear conversation history

@app.post("/chat/clear")
def clear_chat(
    user: dict = Depends(get_current_user)
):

    conversation_memories.pop(
        user["id"],
        None
    )

    return {
        "message": "Conversation history cleared"
    }


# Protected admin endpoint

@app.get("/admin/dashboard")
def admin_dashboard(
    user: dict = Depends(require_admin)
):

    return {
        "message": "Welcome to Admin Dashboard",
        "username": user["username"],
        "role": user["role"]
    }
from fastapi import UploadFile, File, HTTPException
from pathlib import Path
from backend.document_processor import process_document
from backend.embeddings import store_documents


DOCUMENT_DIR = Path(__file__).resolve().parent.parent / "data" / "documents"
DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}
MAX_FILE_SIZE = 10 * 1024 * 1024


@app.post("/admin/upload")
def upload_document(
    file: UploadFile = File(...),
    user: dict = Depends(require_admin)
):
    filename = file.filename or ""

    if not filename or "/" in filename or "\\" in filename or ":" in filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are allowed"
        )

    content = file.file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 10 MB"
        )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="File is empty"
        )

    file_path = DOCUMENT_DIR / filename

    try:
        with file_path.open("xb") as output:
            output.write(content)

    except FileExistsError:
        raise HTTPException(
            status_code=409,
            detail="Document already exists"
        )

    try:
        chunks = process_document(file_path)

        if not chunks:
            raise ValueError("No text found")

        store_documents(chunks)

        return {
            "message": "Document uploaded successfully",
            "filename": filename,
            "chunks_created": len(chunks),
            "uploaded_by": user["username"],
            "status": "Indexed successfully"
        }

    except Exception:
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        )