import requests
import json
import os 
from dotenv import load_dotenv

load_dotenv()

def send_chat_message(message, user_profile=None, model="openai/gpt-3.5-turbo", api_key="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"):
   
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
    }
    
    # Create context from user profile
    context = ""
    if user_profile:
        context = "User Profile Information:\n"
        for key, value in user_profile.items():
            if value:  # Only include non-empty fields
                context += f"- {key}: {value}\n"
        context += "\nPlease consider this information when responding to: "
    
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful healthcare assistant. Provide personalized advice based on the user's profile information when available."
            },
            {
                "role": "user",
                "content": f"{context}{message}" if context else message
            }
        ]
    }
    
    response = requests.post(
        url=url,
        headers=headers,
        data=json.dumps(payload)
    )
    print(response.json())
    return response.json()