from fetch_data.mockaroo_fetcher import load_raw_data
from transform.bronze_transform import bronze_transform
from transform.silver_transform import silver_transform
from transform.gold_transform import gold_transform

from logger import logger
from config.paths import RAW_DATA_PATH

from utils.registry_utils import (
    get_processed_files,
    mark_as_processed
)


def run_pipeline():

    logger.info("Pipeline started")

    current_file = str(RAW_DATA_PATH)

    processed_files = get_processed_files()

    if current_file in processed_files:
        logger.info("File already processed. Skipping pipeline.")
        return

    # Step 1
    data = load_raw_data()
    logger.info("Raw data loaded")

    # Step 2
    bronze_transform(data)
    logger.info("Bronze transformation completed")

    # Step 3
    silver_transform()
    logger.info("Silver transformation completed")

    # Step 4
    gold_transform()
    logger.info("Gold transformation completed")

    mark_as_processed(current_file)
    logger.info("File marked as processed")

    logger.info("Pipeline finished successfully")


if __name__ == "__main__":
    run_pipeline()