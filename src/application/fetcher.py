import logging
from datetime import date, timedelta
from src.infrastructure.clients.cbr import Source
from typing import Optional, List
from tqdm import tqdm
from tqdm.contrib.logging import logging_redirect_tqdm
from src.infrastructure.storage.storage import FileHandler
import config as cfg

BEER = '🍺'
MEN = '🙂'

logging.basicConfig(level = logging.WARNING)

class DataFetcher:

    def __init__(self, source: Source):
        self.source = source

    def get_rates_by_period(self, date_from_at: date, date_to_at: date) -> Optional[List]:
        total_days = (date_to_at - date_from_at).days + 1
        current_time = date_from_at
        all_rates = []
        with logging_redirect_tqdm():
            for _ in tqdm(range(total_days), desc="Получение курсов валют", bar_format=f"{{l_bar}}{BEER}{{bar}}{MEN}{{r_bar}}"):
                rate = self.source.get_rate(current_time)
                if rate:
                    all_rates.append(rate)
                current_time += timedelta(days=1)
        return all_rates

    def backfill_missing_rates(self):
        date_to = date.today()
        file_ = FileHandler(cfg.DEFAULT_FILE_PATH)
        data = file_.read_json()
        date_from = date.fromisoformat(max(data.keys(), key = lambda s: date.fromisoformat(s), default = None))
        print(type(date_to).__name__, type(date_from).__name__, date_from)
        return self.get_rates_by_period(date_from, date_to)



