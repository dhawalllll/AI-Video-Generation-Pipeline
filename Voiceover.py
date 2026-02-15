import edge_tts
import asyncio

async def create_voice(text):
    communicate = edge_tts.Communicate(text, "en-US-AriaNeural")
    await communicate.save("voice.mp3")

def generate_voice(text):
    asyncio.run(create_voice(text))
    