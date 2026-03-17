# AI Expense Tracker

A personal AI-powered expense tracking system that uses Telegram as the interface, Groq LLM for intelligent parsing, and Google Sheets/Drive for storage.

## Features

- Log expenses via text or receipt images in Telegram
- Automatic extraction of expense details using OCR + LLM
- Structured data stored in Google Sheets
- Receipt images uploaded to Google Drive
- Single-user, privacy-focused, free-tier friendly

## Tech Stack

- **Backend:** FastAPI + Uvicorn
- **Bot Interface:** Telegram (python-telegram-bot)
- **AI Pipeline:** LangGraph + Groq (LLaMA)
- **OCR:** Tesseract
- **Storage:** Google Sheets + Google Drive
- **Deployment:** Railway

## Setup

1. Clone the repository:

```bash
git clone https://github.com/Saxena611/ai-expense-tracker.git
cd ai-expense-tracker
```

2. Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

5. Run locally:

```bash
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint         | Description                      |
| ------ | ---------------- | -------------------------------- |
| GET    | `/health`        | Health check                     |
| POST   | `/webhook`       | Telegram webhook receiver        |
| POST   | `/process/text`  | Process text expense (curl test) |
| POST   | `/process/image` | Process image expense (curl test)|

## Deployment

Deployed on Railway with webhook integration to Telegram.

## License

Private / Personal Use
