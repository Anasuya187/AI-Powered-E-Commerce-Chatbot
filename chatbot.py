import os
from openai import OpenAI

# Create the OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_response(user_input):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an AI shopping assistant for an e-commerce website like Myntra."},
                {"role": "user", "content": user_input}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ Error: {str(e)}"



