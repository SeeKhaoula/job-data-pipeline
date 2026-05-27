from fetch_data.mockaroo_fetcher import load_raw_data

from transform.bronze_transform import bronze_transform

from logger import logger



def run_pipeline():

    logger.info("Pipeline started")


    # Step 1
    load_raw_data()
    logger.info("Raw data loaded")


    # Step 2
    bronze_transform()
    logger.info("Bronze transformation completed")


    logger.info("Pipeline finished successfully")



if __name__ == "__main__":
    run_pipeline()
