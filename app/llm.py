import asyncio
from typing import AsyncGenerator

async def stream_reply(text: str) -> AsyncGenerator[str, None]:
    """
    Mock LLM streaming: text ko chhote chunks me stream karta hai.
    Baad me yahin real LLM (OpenAI/Groq) ka streaming laga denge.
    """
    reply = f"AI says: {text}"
    for token in reply.split(" "):
        await asyncio.sleep(0.2)  # typing delay
        yield token + " "
