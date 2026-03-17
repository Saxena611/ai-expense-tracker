from typing import Optional, TypedDict


class AgentState(TypedDict, total=False):
    input_text: str
    input_type: str  # "text" or "image"
    image_path: Optional[str]
    ocr_text: str
    parsed_data: dict
    drive_link: str
    sheet_written: bool
    error: Optional[str]
