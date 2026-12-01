# AI-Based Student Study Assistant (Backend API)

A RESTful backend API built with **FastAPI** and the **Google GenAI SDK** that allows students to upload lecture notes, PDFs, or images to generate structured summaries, quizzes, flashcards, and Q&A explanations.

## Features
* **Multi-Format File Upload:** Supports `PDF`, `TXT`, `PNG`, and `JPG` study materials via `multipart/form-data`.
* **4 Study Modes:** Generate exam-ready summaries, multiple-choice quizzes, Q&A flashcards, or custom topic explanations.
* **Automatic Cleanup:** Deletes temporary files from both local storage and Gemini servers immediately after processing.
* **Interactive API Docs:** Built-in Swagger UI at `/docs` for testing endpoints directly in the browser.

## Tech Stack
* **Framework:** FastAPI (Python)
* **Server:** Uvicorn
* **AI Integration:** Google Gemini API (`google-genai`)
* **File Handling & Config:** `python-multipart`, `python-dotenv`

## Project Structure
```text
├── app/
│   ├── __init__.py
│   ├── main.py          # REST API endpoints & file upload validation
│   └── ai_service.py    # Gemini Files API & prompt orchestration
├── .env.example         # Environment variable template
├── .gitignore
├── requirements.txt
└── README.md