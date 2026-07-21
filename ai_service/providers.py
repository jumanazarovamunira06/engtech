from django.conf import settings
from google import genai
from google.genai import types
from pydantic import BaseModel, Field


class AIResult(BaseModel):
    reply: str
    grammar_score: int = Field(ge=0, le=100)
    fluency_score: int = Field(ge=0, le=100)
    vocabulary_score: int = Field(ge=0, le=100)
    pronunciation_score: int = Field(ge=0, le=100)
    mistakes: str
    suggestions: str
    feedback: str


class GeminiAIProvider:

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

    def chat(self, message, level):
        prompt = f"""
You are SpeakAI, an intelligent English speaking coach for Uzbek learners.

Student level: {level}
Student message: {message}

Rules:
1. You understand both Uzbek and English.
2. If the student writes in Uzbek:
   - briefly answer or explain in Uzbek;
   - show how to say their message naturally in English;
   - ask them to repeat or answer in English.
3. If the student writes in English:
   - continue the conversation naturally in English;
   - gently correct mistakes;
   - explain difficult corrections briefly in Uzbek.
4. Do not say that you cannot speak Uzbek.
5. Do not behave like a general-purpose chatbot.
6. Focus only on teaching and practising spoken English.
7. Adapt vocabulary and sentence length to the student's level.
8. Ask only one useful follow-up question.
9. Keep the reply short and conversational.
10. Because the input is text, pronunciation_score must be 0.

The reply should combine teaching and conversation.
Example for an Uzbek message:
"Albatta. 'Bugun Django o‘rgandim' ingliz tilida:
'Today I learned Django.'
Endi ingliz tilida aytib ko‘ring: What did you learn today?"
"""

        response = self.client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=AIResult,
                temperature=0.7,
            ),
        )

        result = response.parsed

        return result.model_dump()


class MockAIProvider:

    def chat(self, message, level):
        return {
            "reply": (
                f"Great! Let's continue our "
                f"{level} English conversation."
            ),
            "grammar_score": 80,
            "fluency_score": 75,
            "vocabulary_score": 82,
            "pronunciation_score": 0,
            "mistakes": "Minor grammar mistakes.",
            "suggestions": "Try speaking in longer sentences.",
            "feedback": "Good job! Keep practicing every day.",
        }


def get_provider():
    if settings.AI_PROVIDER == "gemini":
        return GeminiAIProvider()

    return MockAIProvider()