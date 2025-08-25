from datetime import date

from src.infrastructure.clients.cbr import CbrSource
from src.application.fetcher import DataFetcher
import src.application.jobs as jobs
from src.infrastructure.storage.storage import FileHandler
from src.application.transformer import transform_json_from_cbr
import config as cfg
import asyncio
import src.infrastructure.clients.telegram.telegram_client as telega
import logging
import src.models.rate as rate

def fetch_and_save_rates():
    data_fetcher = DataFetcher(CbrSource())
    data = (transform_json_from_cbr(
        data_fetcher.backfill_missing_rates()
        #data_fetcher.get_rates_by_period(date(2025, 6, 1), date(2025, 8, 17)))
    ))
    file = FileHandler(cfg.DEFAULT_FILE_PATH)
    file.write_json(data)


async def main():
    # fetch_and_save_rates()
    bot = telega.TelegramBotClient("8235004882:AAFieSL9X5kETLGhaRAYFHj5w4QZuK2ksNg")
    # print(rate.get(date(2025, 8, 15)))
    jobs.update_currency_rate_job()
    await asyncio.Event().wait()

    try:
        logging.info("Starting bot...")
        await bot.run()
        # Этот цикл не даст функции main завершиться
        while True:
            await asyncio.sleep(3600)  # "Спим" в цикле, чтобы не нагружать процессор
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot stopped by user.")
    finally:
        logging.info("Stopping bot...")
        await bot.stop()

    # print(await bot.get_me())
    # print((await bot.get_updates())[1])

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Program interrupted.")