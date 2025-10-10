from groq import Groq

client = Groq(api_key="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")

chat_completion = client.chat.completions.create(
    model="llama3-8b-8192",
    messages=[
        {"role": "system", "content": "You are an AI shopping assistant."},
        {"role": "user", "content": "Show me red dresses under ₹2000"}
    ]
)

print(chat_completion.choices[0].message.content)
