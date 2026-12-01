import os
from google import genai


def load_dotenv() -> None:
    """Load key=value settings from a nearby .env file without an extra dependency."""
    env_path = os.path.join(os.getcwd(), ".env")
    if not os.path.isfile(env_path):
        return

    with open(env_path, "r", encoding="utf-8") as env_file:
        for line in env_file:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key:
                os.environ.setdefault(key, value)


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_study_aid(file_path: str, mode: str, custom_question: str = "") -> str:
    # 1. Upload the study file to Gemini Files API
    uploaded_file = client.files.upload(file=file_path)

    # 2. Select prompt based on requested study mode
    task_prompts = {
        "summary": "Create a structured, exam-ready summary with headings, key definitions, and bullet points.",
        "quiz": "Generate 5 multiple-choice questions with 4 options each, followed by the correct answers and explanations.",
        "flashcards": "Extract the 10 most important concepts as Question & Answer flashcards.",
        "qa": custom_question or "Explain the main topics in this document clearly for a college student."
    }

    prompt = task_prompts.get(mode, task_prompts["summary"])

    try:
        # 3. Generate study material using Gemini
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=[uploaded_file, prompt]
        )
        return response.text
    finally:
        # 4. Delete file from Gemini servers after processing
        client.files.delete(name=uploaded_file.name)