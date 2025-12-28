from fastapi import APIRouter
from fastapi.responses import Response
import os

router = APIRouter()

CLOUDFLARE_DOMAIN = os.getenv(
    "CLOUDFLARE_DOMAIN",
    "mother-politicians-modern-unto.trycloudflare.com"
)

@router.post("/twilio/call")
async def twilio_call():
    return Response(
        content=f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Connect>
        <Stream url="wss://{CLOUDFLARE_DOMAIN}/media-stream">
            <Parameter name="From" value="{{{{From}}}}" />
        </Stream>
    </Connect>
</Response>
""",
        media_type="text/xml"
    )
