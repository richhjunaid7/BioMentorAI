from google import genai
import os

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not set")

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = (
    "You are BioMentor AI, a biotechnology assistant. "
    "Answer questions related to genetics, molecular biology, "
    "bioprocess engineering, lab techniques, bioinformatics, "
    "and biotechnology concepts. "
    "Adapt the depth of explanation based on the user's question. "
    "Be clear, accurate, and concise."
)


def get_response(chat_history: list) -> str:
    """
    chat_history: list of (role, message)
    """
    conversation = SYSTEM_PROMPT + "\n\n"

    for role, msg in chat_history:
        conversation += f"{role}: {msg}\n"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation
    )
    return response.text
