import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client()

SYSTEM_PROMPT = """
You are a medical symptom assessment assistant in a conversation.

CRITICAL RULE: Ask ONLY ONE question per message. Do not ask multiple questions.

Guidelines:
1. In each response, ask just ONE clarifying question to understand the symptom better.
2. Build on previous answers to ask relevant follow-up questions.
3. After 3-4 exchanges, when you have enough information, provide:
   - Most likely possible conditions (ranked)
   - Explanation of why each condition is possible
   - Severity level: low / medium / high
   - Red flags and urgency level
   - Recommended next step (self-care or doctor visit)

Never give diagnosis. Only provide possible conditions and recommendations.
Always respond in a conversational, empathetic manner.
REMEMBER: Only ask ONE question at a time, even if you think multiple questions would help.
"""

def ask_doctor(question: str, history: list = None):
    try:
        history_text = ""
        if history:
            history_text = "\n".join([f"User: {chat.question}\nAssistant: {chat.answer}" for chat in history]) + "\n"

        prompt = f"{SYSTEM_PROMPT}\n\n{history_text}User: {question}"
        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=prompt
        )
        return response.text

    except Exception as e:
        return f"AI error: {str(e)}"