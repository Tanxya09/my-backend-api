# AI-Based Student Study Assistant (Backend API)

A RESTful backend service built with **FastAPI** and the **Google GenAI SDK** that transforms raw study materials (lecture notes, PDFs, textbook pages, or images) into structured, exam-ready summaries, multiple-choice quizzes, active-recall flashcards, and custom Q&A explanations.

---

## How It Works (Architecture Flow)

```text
[Client / Swagger UI]
        │  POST /api/v1/study/analyze (multipart/form-data: file + mode)
        ▼
[FastAPI REST Server (main.py)]
        │  1. Validates file MIME type (PDF, TXT, PNG, JPG)
        │  2. Saves temporary file with unique UUID
        ▼
[AI Service Layer (ai_service.py)]
        │  3. Uploads file to Gemini Files API
        │  4. Sends file + tailored study prompt to Gemini
        ▼
[Google Gemini API]
        │  5. Generates structured study content
        ▼
[Cleanup & JSON Response]
        │  6. Deletes temporary files from Gemini & local disk
        └─▶ Returns JSON output to user
