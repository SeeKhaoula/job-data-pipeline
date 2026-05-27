import schedule
import time

from main import run_pipeline



# Run every 1 minute
schedule.every(1).minutes.do(run_pipeline)



print("Scheduler started...")


while True:

    schedule.run_pending()

    time.sleep(1)