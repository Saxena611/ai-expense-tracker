# Development Plan: AI-Powered Expense Tracker

## Strategy

Build boilerplate code first with complete end-to-end integration (stub logic), deploy early on Railway, test with curl, integrate Telegram via BotFather, then fill in real logic feature by feature.

---

## Step 1: Project Scaffolding

**Goal:** Repository, dependencies, project structure — everything needed before writing any logic.

**Tasks:**

- Initialize git repo
- Create Python virtual environment
- Create `requirements.txt` with all dependencies
- Set up project folder structure:

```
reimbursement-tracker/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app + webhook endpoint
│   ├── config.py             # Env vars, settings
│   ├── bot/
│   │   ├── __init__.py
│   │   └── handler.py        # Telegram message routing
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── graph.py          # LangGraph pipeline
│   │   └── state.py          # State schema
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ocr.py            # Tesseract OCR
│   │   ├── llm.py            # Groq LLM
│   │   ├── sheets.py         # Google Sheets
│   │   └── drive.py          # Google Drive
│   └── models/
│       ├── __init__.py
│       └── expense.py        # Pydantic models
├── .env.example
├── .gitignore
├── Procfile
├── requirements.txt
└── README.md
```

- Create `.env.example` with all required env var placeholders (`BOT_TOKEN`, `GROQ_API_KEY`, `GOOGLE_CREDENTIALS`, `ALLOWED_CHAT_ID`)
- Create `.gitignore` (Python, .env, __pycache__, etc.)
- Create `Procfile` for Railway

**Exit Criteria:** `pip install -r requirements.txt` succeeds, folder structure is in place.

---

## Step 2: FastAPI Skeleton with Stub Endpoints

**Goal:** A running API server with all endpoints wired up, returning hardcoded/mock responses. No real logic yet.

**Tasks:**

- `main.py` — FastAPI app with:
  - `GET /health` — returns `{"status": "ok"}`
  - `POST /webhook` — accepts Telegram webhook payload, identifies text vs image, calls stub handlers, returns 200
  - `POST /process/text` — direct text processing endpoint (for curl testing without Telegram)
  - `POST /process/image` — direct image processing endpoint (for curl testing)
- `config.py` — load env vars via `python-dotenv`
- `models/expense.py` — Pydantic models for `ExpenseData`, `WebhookPayload`, `ProcessResponse`
- `bot/handler.py` — stub functions: `handle_text_message()` and `handle_image_message()` that return hardcoded mock expense data
- `services/ocr.py` — stub `extract_text(image_path) -> str` returns `"mock OCR text"`
- `services/llm.py` — stub `parse_expense(text) -> dict` returns hardcoded expense JSON
- `services/sheets.py` — stub `append_expense(data) -> bool` returns `True`
- `services/drive.py` — stub `upload_receipt(image_path) -> str` returns `"https://mock-drive-link"`
- `agent/state.py` — define `AgentState` TypedDict
- `agent/graph.py` — stub LangGraph with nodes that just pass state through

**Test:**

```bash
uvicorn app.main:app --reload
curl http://localhost:8000/health
curl -X POST http://localhost:8000/process/text \
  -H "Content-Type: application/json" \
  -d '{"text": "Paid 500 for dinner"}'
```

**Exit Criteria:** All endpoints return expected mock responses locally.

---

## Step 3: Deploy to Railway + Test with curl

**Goal:** Get the stub API live on the internet. Validate deployment pipeline works.

**Tasks:**

- Create GitHub repository, push code
- Create Railway project, connect repo
- Add environment variables (can use dummy values for now except `PORT`)
- Deploy and verify

**Test:**

```bash
curl https://<railway-url>/health
curl -X POST https://<railway-url>/process/text \
  -H "Content-Type: application/json" \
  -d '{"text": "Paid 500 for dinner at hotel"}'
curl -X POST https://<railway-url>/webhook \
  -H "Content-Type: application/json" \
  -d '<simulated telegram payload>'
```

**Exit Criteria:** All endpoints return expected mock responses from the live Railway URL.

---

## Step 4: Telegram Bot Integration (BotFather + Webhook)

**Goal:** Send a message in Telegram, get a stub response back. Full round-trip works.

**Tasks:**

- Create bot via BotFather, obtain `BOT_TOKEN`
- Add `BOT_TOKEN` to Railway env vars
- Update `/webhook` endpoint to properly parse Telegram `Update` objects
- Implement `send_message()` utility to reply back to user via Telegram API
- Set webhook:

```
https://api.telegram.org/bot<TOKEN>/setWebhook?url=<RAILWAY_URL>/webhook
```

- Wire `handle_text_message()` to respond with mock expense data formatted as a readable message
- Wire `handle_image_message()` to respond with a "received your image" stub message

**Test:** Send "Paid 500 for dinner" in Telegram → Bot replies with mock structured response. Send an image → Bot acknowledges receipt.

**Exit Criteria:** Full Telegram round-trip works with stub data.

---

## Step 5: LLM Integration (Groq) — Real Text Parsing

**Goal:** Replace the stub LLM parser with actual Groq API calls.

**Tasks:**

- Get Groq API key, add to Railway env vars
- Implement `services/llm.py`:
  - Create prompt template that instructs the LLM to extract `{amount, currency, category, merchant, location, date, description}` from text
  - Call Groq API (llama3 or similar model)
  - Parse and validate response JSON
  - Handle malformed outputs gracefully (retry or return partial data)
- Update `bot/handler.py` to call real LLM instead of stub

**Test:** Send "Paid 750 for lunch at ABC Hotel, Pune" in Telegram → Bot replies with correctly parsed structured data from Groq.

**Exit Criteria:** Natural language expense text gets accurately parsed into structured JSON.

---

## Step 6: OCR Integration (Tesseract)

**Goal:** Extract text from receipt images.

**Tasks:**

- Install Tesseract on Railway (add `Aptfile` or use Docker setup)
- Implement `services/ocr.py`:
  - Download image from Telegram file API
  - Run Tesseract OCR
  - Return extracted text
- Wire image path into the LLM parser so OCR text gets structured

**Test:** Send a receipt photo in Telegram → Bot extracts text and returns parsed expense data.

**Exit Criteria:** Receipt images are converted to text and parsed into structured expense data.

---

## Step 7: Google Sheets Integration

**Goal:** Persist parsed expenses to a Google Sheet.

**Tasks:**

- Create Google Cloud project + service account
- Create Google Sheet, share with service account email
- Add `GOOGLE_CREDENTIALS` (JSON) to Railway env vars
- Implement `services/sheets.py`:
  - Authenticate with service account
  - Open spreadsheet
  - `append_expense()` — appends a row with all expense fields
- Wire into the handler flow (after LLM parsing)

**Test:** Send an expense in Telegram → Verify row appears in Google Sheet.

**Exit Criteria:** Every processed expense creates a new row in the Sheet.

---

## Step 8: Google Drive Integration

**Goal:** Upload receipt images and link them to sheet entries.

**Tasks:**

- Create `ReimbursementTracker/Expenses/` folder structure in Drive
- Share folder with service account
- Implement `services/drive.py`:
  - Upload image file to Drive folder with naming `{date}_{expense_id}.jpg`
  - Set file permissions (viewable by link)
  - Return shareable link
- Update sheets write to include `bill_link` column

**Test:** Send a receipt image → Verify file appears in Drive + link shows up in Sheet.

**Exit Criteria:** Receipt images are stored in Drive with links in the corresponding Sheet row.

---

## Step 9: LangGraph Agent Pipeline

**Goal:** Replace direct function calls with a proper LangGraph orchestration pipeline.

**Tasks:**

- Finalize `agent/state.py` with full `AgentState` schema
- Implement `agent/graph.py`:
  - Define nodes: `ocr_node`, `llm_node`, `drive_upload_node`, `sheets_write_node`
  - Add conditional routing (text input skips OCR, image input goes through OCR first)
  - Compile graph
- Update `bot/handler.py` to invoke the graph instead of calling services directly

**Test:** Both text and image flows work end-to-end through the graph. Same results as before, but architecture is now modular.

**Exit Criteria:** All processing flows through the LangGraph pipeline with correct conditional routing.

---

## Step 10: Security + Response Formatting

**Goal:** Lock down the bot and polish user-facing responses.

**Tasks:**

- Implement `ALLOWED_CHAT_ID` check — reject messages from unauthorized users
- Format Telegram responses:

```
Expense recorded:
₹750 - Food
ABC Hotel, Pune
📎 Receipt uploaded
```

- Add error handling with user-friendly messages

**Test:** Message from unauthorized user → rejected. Normal expense → formatted response.

**Exit Criteria:** Only authorized user can use the bot. Responses are clean and informative.

---

## Step 11: Enhancements (Future Iterations)

**Goal:** Add polish and power-user features.

**Candidates (pick as needed):**

- `/summary` command — monthly expense summary
- Confirmation step before saving ("Does this look right? Y/N")
- `/edit` command — edit last entry
- Duplicate detection
- Category auto-learning from history
- Voice input support

---

## Quick Reference: Testing Checkpoints

| Step | What You Build          | How You Test                               |
| ---- | ----------------------- | ------------------------------------------ |
| 1    | Scaffolding             | Files exist, `pip install` works           |
| 2    | Stub API                | `curl localhost:8000/health`               |
| 3    | Railway deploy          | `curl <railway-url>/health`                |
| 4    | Telegram bot            | Send message in Telegram, get mock reply   |
| 5    | Groq LLM               | Text message → real parsed expense reply   |
| 6    | Tesseract OCR           | Image message → parsed receipt data        |
| 7    | Google Sheets           | Expense appears as row in Sheet            |
| 8    | Google Drive            | Receipt image uploaded, link in Sheet      |
| 9    | LangGraph               | Same results, graph-based orchestration    |
| 10   | Security + UX           | Auth check + formatted responses           |
