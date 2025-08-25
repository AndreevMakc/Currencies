from datetime import date, datetime
from src.infrastructure.storage.storage import FileHandler
from typing import Optional
import config as cfg

def get(date_: date) -> Optional[dict]:
    file_handler = FileHandler(cfg.DEFAULT_FILE_PATH)
    data = file_handler.read_json()
    date_str = date_.strftime("%Y-%m-%d")
    if data.get(date_str) is not None:
        return data[date_str]
    return None