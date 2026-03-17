async def parse_expense(text: str) -> dict:
    """Parse raw text into structured expense data using LLM. Currently returns stub data."""
    return {
        "amount": 500.0,
        "currency": "INR",
        "category": "Food",
        "merchant": "ABC Hotel",
        "location": "Pune",
        "date": "2026-03-17",
        "description": "Dinner at ABC Hotel",
    }
