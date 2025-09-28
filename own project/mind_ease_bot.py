from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
base_url = "https://generativelanguage.googleapis.com/v1beta/openai"
client = OpenAI(base_url=base_url, api_key=api_key)

mind_coach = "You are a helpful and empathetic mental wellness coach."

def mind_ease_chat(user_message, history):
    messages = [{"role": "system", "content": mind_coach}]
    messages.extend(history)
    messages.append({"role": "user", "content": user_message})
    
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=messages
    )
    
    return response.choices[0].message.content
