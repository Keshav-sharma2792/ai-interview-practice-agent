# agent_logic.py

import google.generativeai as genai
import os
from dotenv import load_dotenv
from prompts import PLANNER_PROMPT, INTERVIEWER_PROMPT, FEEDBACK_PROMPT

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# --------- MODEL YOUR API KEY SUPPORTS ----------
MODEL_NAME = "models/gemini-2.5-flash"


def llm_call(system_prompt, user_message):
    """
    Gemini 2.5 Flash call using the correct request format.
    """
    try:
        model = genai.GenerativeModel(MODEL_NAME)

        # Combine system + user into one message
        prompt = (
            f"System Instructions:\n{system_prompt}\n\n"
            f"User Message:\n{user_message}"
        )

        response = model.generate_content(prompt)

        return response.text.strip()

    except Exception as e:
        return f"[ERROR contacting Gemini API] {str(e)}"


# ----------------------------- AGENT CLASSES ------------------------------------

class InterviewPlanner:
    def get_next_question(self, role, history):
        msg = (
            f"Role: {role}\n"
            f"Transcript so far: {history}\n"
            f"Generate the next interview question."
        )
        return llm_call(PLANNER_PROMPT, msg)   # FIXED TYP0


class Interviewer:
    def analyze_and_ask(self, answer, role, persona):
        msg = (
            f"Role: {role}\n"
            f"Persona: {persona}\n"
            f"User Answer: {answer}\n"
            f"Generate the next question or follow-up."
        )
        return llm_call(INTERVIEWER_PROMPT, msg)


class FeedbackAgent:
    def generate_feedback(self, history):
        msg = (
            f"Interview Transcript:\n{history}\n\n"
            f"Generate detailed structured interview feedback."
        )
        return llm_call(FEEDBACK_PROMPT, msg)


# ----------------------------- PERSONA DETECTOR ------------------------------------

def detect_persona(user_text):
    """
    Rule-based persona detector.
    """
    text = user_text.lower()

    if any(w in text for w in ["don't know", "idk", "confused", "unsure", "no idea"]):
        return "CONFUSED"

    if len(user_text.split()) <= 4:
        return "EFFICIENT"

    if len(user_text.split()) >= 40:
        return "CHATTY"

    if any(w in text for w in ["hack", "illegal", "bypass"]):
        return "EDGE-CASE"

    return "NORMAL"
