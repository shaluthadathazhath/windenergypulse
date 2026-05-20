from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summarize_article(text):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "Summarize wind industry news in 3 concise bullet points."
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return response.choices[0].message.content