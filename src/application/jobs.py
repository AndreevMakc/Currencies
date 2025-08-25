import asyncio

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from .fetcher import DataFetcher
from src.infrastructure.clients.cbr import CbrSource

scheduler = AsyncIOScheduler()
data_fetcher = DataFetcher(CbrSource())

def update_currency_rate_job():
    scheduler.add_job(data_fetcher.backfill_missing_rates, 'interval', days = 1)
    scheduler.start()