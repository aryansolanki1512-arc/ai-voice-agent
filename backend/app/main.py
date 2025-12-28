from dotenv import load_dotenv
load_dotenv()

import os, json, base64, asyncio, audioop, wave, io, httpx, websockets
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

# Routers
from app.api.v1.twilio_webhook import router as twilio_router
from app.api.v1.admin import router as admin_router

# App logic
from app.ai.intent_detector import detect_intent
from app.ai.response_generator import generate_response
from app.db.init_db import init_db
from app.db.database import get_db
from app.utils.sms import send_sms

# -------------------------
# App
# -------------------------
app = FastAPI(title="Healthcare AI Voice Agent")
app.include_router(twilio_router, prefix="/api/v1")
app.include_router(admin_router, prefix="/api/v1")

# ✅ INIT DB ONCE (IMPORTANT FIX)
@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/")
async def root():
    return {"message": "Healthcare AI Voice Agent Backend Running 🚀"}

# -------------------------
# Conversation memory
# -------------------------
conversation_state = {}

# -------------------------
# Helper: websocket state
# -------------------------
def is_ws_open(ws: WebSocket):
    return ws.client_state.name == "CONNECTED"

# -------------------------
# 🔊 Speak audio to Twilio
# -------------------------
async def speak_to_twilio(text, twilio_ws, stream_sid):
    if not is_ws_open(twilio_ws):
        return

    print("🔊 Speaking:", text)

    tts_url = (
        "https://api.deepgram.com/v1/speak"
        "?model=aura-asteria-en"
        "&container=wav"
        "&encoding=linear16"
        "&sample_rate=8000"
    )

    headers = {
        "Authorization": f"Token {os.getenv('DEEPGRAM_API_KEY')}",
        "Content-Type": "application/json",
    }

    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.post(tts_url, headers=headers, json={"text": text})

    if not resp.content.startswith(b"RIFF"):
        return

    with wave.open(io.BytesIO(resp.content), "rb") as wf:
        pcm16 = wf.readframes(wf.getnframes())

    mulaw = audioop.lin2ulaw(pcm16, 2)

    for i in range(0, len(mulaw), 160):
        if not is_ws_open(twilio_ws):
            return

        payload = base64.b64encode(mulaw[i:i+160]).decode()
        await twilio_ws.send_text(json.dumps({
            "event": "media",
            "streamSid": stream_sid,
            "media": {"payload": payload}
        }))
        await asyncio.sleep(0.02)

# -------------------------
# 📞 Media Stream
# -------------------------
@app.websocket("/media-stream")
async def media_stream(websocket: WebSocket):
    await websocket.accept()
    print("🔗 Media stream connected")

    stream_sid = None

    stt_url = (
        "wss://api.deepgram.com/v1/listen"
        "?encoding=mulaw&sample_rate=8000&channels=1"
        "&language=en&punctuate=true&interim_results=false"
    )

    headers = {"Authorization": f"Token {os.getenv('DEEPGRAM_API_KEY')}"}

    async with websockets.connect(stt_url, extra_headers=headers) as dg_ws:

        async def receive_transcripts():
            async for msg in dg_ws:
                if not is_ws_open(websocket):
                    return

                data = json.loads(msg)
                if "channel" not in data:
                    continue

                transcript = data["channel"]["alternatives"][0]["transcript"]
                if not transcript:
                    continue

                state = conversation_state.get(stream_sid)
                if not state or state["completed"]:
                    continue

                print("🗣 User:", transcript)

                intent = detect_intent(transcript)
                intent_name = intent["intent"]

                # --------------------
                # START BOOKING
                # --------------------
                if intent_name == "BOOK_APPOINTMENT" and not state["booking_started"]:
                    state["booking_started"] = True
                    await speak_to_twilio(
                        "Sure, I can help you book an appointment. May I have your name please?",
                        websocket,
                        stream_sid
                    )
                    continue

                # --------------------
                # NAME
                # --------------------
                if (
                    state["booking_started"]
                    and state["name"] is None
                    and intent_name in ["UNKNOWN", "PROVIDE_NAME"]
                ):
                    state["name"] = intent.get("name_text", transcript.strip())
                    await speak_to_twilio(
                        f"Thanks {state['name']}. Please tell me the date you prefer.",
                        websocket,
                        stream_sid
                    )
                    continue

                # --------------------
                # DATE
                # --------------------
                if intent_name == "PROVIDE_DATE" and state["name"] and not state["date"]:
                    state["date"] = intent.get("date_text")
                    await speak_to_twilio(
                        "What time works best for you?",
                        websocket,
                        stream_sid
                    )
                    continue

                # --------------------
                # TIME → SAVE (SAFE)
                # --------------------
                if (
                    intent_name == "PROVIDE_TIME"
                    and state["name"]
                    and state["date"]
                    and not state["saved"]
                ):
                    state["time"] = intent.get("time_text")

                    try:
                        db = get_db()
                        db.execute(
                            "INSERT INTO appointments (name, phone, date, time) VALUES (?, ?, ?, ?)",
                            (state["name"], state["phone"], state["date"], state["time"])
                        )
                        db.commit()
                        db.close()
                    except Exception as e:
                        print("❌ DB ERROR:", e)
                        await speak_to_twilio(
                            "Sorry, there was an issue saving your appointment. Please try again.",
                            websocket,
                            stream_sid
                        )
                        return

                    try:
                        send_sms(
                            state["phone"],
                            f"✅ Appointment confirmed for {state['date']} at {state['time']}."
                        )
                    except Exception:
                        pass

                    state["saved"] = True

                    await speak_to_twilio(
                        f"Your appointment is confirmed for {state['date']} at {state['time']}. "
                        "Is there anything else I can help you with?",
                        websocket,
                        stream_sid
                    )
                    continue

                # --------------------
                # CONFIRMATION
                # --------------------
                if intent_name == "CONFIRMATION" and state["saved"]:
                    state["completed"] = True
                    await speak_to_twilio(
                        "Alright. Thank you for calling. Have a great day!",
                        websocket,
                        stream_sid
                    )
                    await asyncio.sleep(1.2)
                    return

                # --------------------
                # GENERIC
                # --------------------
                if not state["booking_started"]:
                    response = generate_response(intent)
                    await speak_to_twilio(response, websocket, stream_sid)

        asyncio.create_task(receive_transcripts())

        try:
            while True:
                raw = await websocket.receive_text()
                msg = json.loads(raw)

                if msg["event"] == "start":
                    stream_sid = msg["start"]["streamSid"]
                    caller = msg["start"].get("customParameters", {}).get("From")

                    conversation_state[stream_sid] = {
                        "booking_started": False,
                        "name": None,
                        "date": None,
                        "time": None,
                        "saved": False,
                        "completed": False,
                        "phone": caller
                    }

                    await speak_to_twilio(
                        "Hello, this is your AI healthcare assistant. How can I help you today?",
                        websocket,
                        stream_sid
                    )

                elif msg["event"] == "media":
                    await dg_ws.send(base64.b64decode(msg["media"]["payload"]))

        except WebSocketDisconnect:
            print("📴 Twilio disconnected")
        finally:
            conversation_state.pop(stream_sid, None)
            await dg_ws.close()
            print("🛑 Deepgram closed")
