from app.models.expense import ExpenseData, ProcessResponse
from app.services.llm import parse_expense
from app.services.ocr import extract_text
from app.services.sheets import append_expense
from app.services.drive import upload_receipt


async def handle_text_message(text: str) -> ProcessResponse:
    """Process a text expense message. Currently uses stub services."""
    parsed = await parse_expense(text)
    expense = ExpenseData(**parsed)
    await append_expense(parsed)

    return ProcessResponse(
        success=True,
        message=f"Expense recorded: ₹{expense.amount} - {expense.category}",
        data=expense,
    )


async def handle_image_message(image_path: str) -> ProcessResponse:
    """Process an image expense message. Currently uses stub services."""
    ocr_text = await extract_text(image_path)
    parsed = await parse_expense(ocr_text)
    expense = ExpenseData(**parsed)
    drive_link = await upload_receipt(image_path)
    expense.bill_link = drive_link
    await append_expense(parsed)

    return ProcessResponse(
        success=True,
        message=f"Expense recorded: ₹{expense.amount} - {expense.category}\n📎 Receipt uploaded",
        data=expense,
    )
