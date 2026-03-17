# AI-Powered Expense Tracker (Telegram + LangGraph + Google Sheets)

## Overview

This project is a **personal AI expense tracking system** that allows a user to:

* Log expenses via **text or images**
* Automatically extract expense details using **OCR + LLM**
* Store structured data in **Google Sheets**
* Upload receipts to **Google Drive**
* Interact through a **Telegram bot interface**

The system is designed to be:

* Minimal
* Cost-effective (free-tier friendly)
* Private (single-user)
* Extensible (agent-based architecture)

---

# Architecture

```
User (Telegram)
     |
Telegram Bot (Webhook / Polling)
     |
Python Backend (FastAPI)
     |
LangGraph Agent
     |
Processing Layer
 ├── OCR (Tesseract)
 ├── LLM (Groq)
     |
Storage Layer
 ├── Google Sheets (structured data)
 └── Google Drive (receipts)
```

---

# Core Components

## 1. Telegram Bot (Interface Layer)

Acts as the primary interaction channel.

### Responsibilities

* Receive user messages (text / image)
* Forward input to backend API
* Send processed responses back to user

### Supported Inputs

* Plain text:

  ```
  Paid 500 for dinner at ABC hotel
  ```

* Image:

  ```
  Upload receipt photo
  ```

---

## 2. FastAPI Backend

Handles all incoming requests and orchestrates processing.

### Responsibilities

* Receive webhook events from Telegram
* Route input (text/image) to agent pipeline
* Return structured response
* Trigger storage operations

---

## 3. LangGraph Agent

Implements a structured, modular processing pipeline.

### State Object

```
{
  input_text: str
  ocr_text: str
  parsed_data: dict
  image_path: str
}
```

---

## 4. Processing Pipeline (LangGraph Nodes)

### OCR Node

* Input: image
* Output: extracted text

### LLM Parsing Node

* Input: raw text (OCR or user input)
* Output: structured JSON

### Drive Upload Node

* Uploads receipt to Google Drive
* Returns file link

### Sheets Write Node

* Writes structured data into Google Sheets

---

## 5. OCR Layer

### Tool

* Tesseract OCR

### Function

* Converts receipt image → raw text

---

## 6. LLM Layer

### Provider

* Groq API

### Role

* Extract structured expense metadata

### Expected Output Format

```
{
  "amount": number,
  "currency": "INR",
  "category": "",
  "merchant": "",
  "location": "",
  "date": "",
  "description": ""
}
```

---

## 7. Storage Layer

### Google Sheets (Database)

Sheet: `expenses`

Columns:

| date | category | amount | merchant | location | description | bill_link |

---

### Google Drive (File Storage)

Structure:

```
ReimbursementTracker/
   Expenses/
      {date}_{expense_id}.jpg
```

---

# Functional Flow

## Case 1: Text Input

```
User → Telegram → FastAPI → LangGraph → LLM → Sheets
```

---

## Case 2: Image Input

```
User → Telegram → download image
     → OCR → LLM → Drive upload → Sheets
```

---

# Phase 1: Project Setup

## Goals

* Initialize project structure
* Configure dependencies
* Setup Telegram bot

### Tasks

* Create Git repository
* Setup Python environment
* Install dependencies:

```
fastapi
uvicorn
python-telegram-bot
langgraph
groq
pytesseract
Pillow
gspread
google-api-python-client
```

* Create Telegram bot via BotFather
* Store BOT_TOKEN securely

---

# Phase 2: Basic Backend API

## Goals

* Build FastAPI service
* Handle Telegram webhook

### Tasks

* Create `/webhook` endpoint

* Parse incoming Telegram payload

* Identify message type:

  * text
  * image

* Implement basic routing:

```
if text → process_text()
if image → process_image()
```

---

# Phase 3: OCR Integration

## Goals

* Extract text from uploaded images

### Tasks

* Download image from Telegram
* Process using Tesseract
* Return extracted text

---

# Phase 4: LLM Integration (Groq)

## Goals

* Convert raw text into structured expense data

### Tasks

* Create prompt template
* Call Groq API
* Parse response JSON
* Handle malformed outputs

---

# Phase 5: LangGraph Agent

## Goals

* Build modular pipeline

### Tasks

* Define state schema

* Implement nodes:

  * OCR
  * LLM parsing
  * Drive upload
  * Sheets write

* Connect nodes in graph

* Compile graph

---

# Phase 6: Google Sheets Integration

## Goals

* Persist structured data

### Tasks

* Create Google Sheet
* Configure service account
* Grant sheet access
* Implement append_row()

---

# Phase 7: Google Drive Integration

## Goals

* Store receipt images

### Tasks

* Create Drive folder
* Upload image via API
* Generate public link
* Attach link to sheet record

---

# Phase 8: Telegram Response System

## Goals

* Provide feedback to user

### Example Response

```
Expense recorded:

₹750 - Food
ABC Hotel, Pune
```

---

# Phase 9: Deployment

## Option A: Railway (Recommended)

### Steps

1. Push code to GitHub

2. Create Railway project

3. Connect repository

4. Add environment variables:

   * BOT_TOKEN
   * GROQ_API_KEY
   * GOOGLE_CREDENTIALS

5. Add Procfile:

```
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```

6. Deploy

---

### Set Telegram Webhook

```
https://api.telegram.org/bot<TOKEN>/setWebhook?url=<RAILWAY_URL>/webhook
```

---

## Option B: Render

### Steps

* Create Web Service
* Add start command:

```
uvicorn main:app --host 0.0.0.0 --port 10000
```

---

## Option C: Local (Development Mode)

### Run Bot

```
uvicorn main:app --reload
```

Use polling instead of webhook.

---

# Phase 10: Security

## Basic Protection

* Allow only specific Telegram user ID

```
if chat_id != ALLOWED_ID:
    reject request
```

---

# Phase 11: Enhancements

## Optional Features

* Confirmation step before saving
* Edit last entry
* Monthly summary command
* Category auto-learning
* Duplicate detection
* Voice input support

---

# Design Principles

* Minimal infrastructure
* Event-driven architecture
* Agent-based processing
* Free-tier friendly
* Modular and extensible

---

# Final Outcome

You will have:

* A **Telegram-based AI assistant**
* Automatic expense logging
* Zero UI maintenance
* Fully serverless experience
* Near-zero cost system

---

# Summary

This system replaces traditional expense tracking apps with a **chat-based AI workflow**, leveraging:

* OCR for image understanding
* LLM for semantic extraction
* LangGraph for orchestration
* Google Sheets as a lightweight database

It is optimized for **simplicity, speed, and personal productivity**.
