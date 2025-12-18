import asyncio
import websockets

async def main():
    uri = "ws://127.0.0.1:8000/ws/session/test123"

    async with websockets.connect(uri) as ws:
        # 1️⃣ Server connection message
        print(await ws.recv())

        # 2️⃣ User message bhejo (IMPORTANT)
        await ws.send("Hello streaming")

        print("AI streaming reply:")
        # 3️⃣ Streaming chunks receive karo
        for _ in range(5):   # 5 chunks expect kar rahe hain
            msg = await ws.recv()
            print(msg, end="", flush=True)

asyncio.run(main())
