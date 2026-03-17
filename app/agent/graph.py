from app.agent.state import AgentState


async def ocr_node(state: AgentState) -> AgentState:
    """OCR processing node. Currently passes through with stub data."""
    state["ocr_text"] = "mock OCR text"
    return state


async def llm_node(state: AgentState) -> AgentState:
    """LLM parsing node. Currently passes through with stub data."""
    state["parsed_data"] = {
        "amount": 500.0,
        "currency": "INR",
        "category": "Food",
        "merchant": "ABC Hotel",
        "location": "Pune",
        "date": "2026-03-17",
        "description": "Dinner",
    }
    return state


async def drive_upload_node(state: AgentState) -> AgentState:
    """Drive upload node. Currently passes through with stub link."""
    state["drive_link"] = "https://drive.google.com/mock-link"
    return state


async def sheets_write_node(state: AgentState) -> AgentState:
    """Sheets write node. Currently passes through with stub flag."""
    state["sheet_written"] = True
    return state
