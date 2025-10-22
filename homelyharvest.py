import os
import logging
from dotenv import load_dotenv
import google.generativeai as genai
from prompts import homelyharvest_ai

# Load environment variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Validate API key
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in environment. Please check your .env file.")

# Configure Gemini
genai.configure(api_key=api_key)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# Optional: Enable logging
logging.basicConfig(level=logging.INFO)

def homelyharvest_chatbot(message, history=None):
    """
    Generates a response from HomelyHarvest AI using Gemini, based on user message and chat history.
    """
    if history is None:
        history = []

    # Build conversation string with persona prompt
    conversation = homelyharvest_ai.strip() + "\n\n"
    for item in history:
        role = item.get("role", "user")
        content = item.get("content", "")
        conversation += f"{role.capitalize()}: {content}\n"
    conversation += f"User: {message}"

    try:
        response = model.generate_content(conversation)
        ai_response = response.text.strip()
        logging.info("Gemini response generated successfully.")
        return ai_response

    except Exception as e:
        logging.error(f"[Gemini API Error] {e}")
        return "Sorry, I'm having trouble connecting to my garden wisdom right now. Please try again soon."




