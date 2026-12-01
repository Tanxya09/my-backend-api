import os
import shutil
import uuid
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from app.ai_service import generate_study_aid

app = FastAPI(
    title="AI-Based Student Study Assistant API",
    description="Upload lecture notes, PDFs, or images to generate summaries, quizzes, flashcards, or Q&A.",
    version="1.0.0"
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_MIME_TYPES = {
    "application/pdf",
    "text/plain",
    "image/png",
    "image/jpeg"
}

@app.get("/")
def health_check():
    return {"status": "running", "interactive_docs": "/docs"}

@app.post("/api/v1/study/analyze")
async def analyze_study_material(
    file: UploadFile = File(...),
    mode: str = Form("summary"),  # Options: summary, quiz, flashcards, qa
    custom_question: str = Form("")
):
    if file.content_type not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{file.content_type}'. Upload PDF, TXT, PNG, or JPG."
        )

    file_ext = os.path.splitext(file.filename)[1]
    temp_filename = f"{uuid.uuid4()}{file_ext}"
    temp_path = os.path.join(UPLOAD_DIR, temp_filename)

    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        result = generate_study_aid(temp_path, mode, custom_question)

        return {
            "filename": file.filename,
            "mode": mode,
            "output": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)