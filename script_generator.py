from groq import Groq
import os
client = Groq(api_key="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")
def generate_script(topic):
    prompt = f"write a 60 second YouT script YouTube script about {topic}"
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
