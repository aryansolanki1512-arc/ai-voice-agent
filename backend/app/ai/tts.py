import os
import base64
import json
import websockets
import asyncio

DEEPGRAM_TTS_URL = "wss://api.deepgram.com/v1/speak?model=aura-asteria-en"

async def speak_text(text: str, twilio_ws):
    """
    Convert text to speech and send audio back to Twilio
    """
    headers = {
        "Authorization": f"Token {os.getenv('DEEPGRAM_API_KEY')}"
    }

    async with websockets.connect(
        DEEPGRAM_TTS_URL,
        extra_headers=headers
    ) as dg_tts_ws:

        # Send text to Deepgram TTS
        await dg_tts_ws.send(json.dumps({
            "type": "Speak",
            "text": text
        }))

        await dg_tts_ws.send(json.dumps({"type": "Flush"}))

        # Receive audio chunks
        async for message in dg_tts_ws:
            data = json.loads(message)

            if data.get("type") == "Audio":
                audio_chunk = base64.b64decode(data["data"])

                # Send audio back to Twilio
                await twilio_ws.send_text(json.dumps({
                    "event": "media",
                    "media": {
                        "payload": base64.b64encode(audio_chunk).decode()
                    }
                }))

            elif data.get("type") == "Flushed":
                break
