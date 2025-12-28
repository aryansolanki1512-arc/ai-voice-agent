from fastapi import APIRouter, Response

router = APIRouter()

@router.post("/twilio/hangup")
async def hangup_call():
    return Response(
        content="""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Hangup/>
</Response>
""",
        media_type="application/xml"
    )
