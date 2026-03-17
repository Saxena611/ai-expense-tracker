from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.models.expense import TextRequest, ImageRequest, ProcessResponse
from app.bot.handler import handle_text_message, handle_image_message

app = FastAPI(
    title="AI Expense Tracker",
    description="Telegram-based AI expense tracking with Groq LLM and Google Sheets",
    version="0.1.0",
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/process/text", response_model=ProcessResponse)
async def process_text(request: TextRequest):
    result = await handle_text_message(request.text)
    return result


@app.post("/process/image", response_model=ProcessResponse)
async def process_image(request: ImageRequest):
    result = await handle_image_message(request.image_url)
    return result


@app.post("/webhook")
async def webhook(request: Request):
    payload = await request.json()

    message = payload.get("message", {})
    chat_id = message.get("chat", {}).get("id")
    text = message.get("text")
    photo = message.get("photo")

    if text:
        result = await handle_text_message(text)
    elif photo:
        result = await handle_image_message("stub-image-path")
    else:
        return JSONResponse(
            content={"status": "ignored", "reason": "unsupported message type"}
        )

    return JSONResponse(content={"status": "processed", "chat_id": chat_id, "response": result.message})
