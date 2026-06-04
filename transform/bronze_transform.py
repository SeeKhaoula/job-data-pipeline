import pandas as pd

from config.paths import CLEAN_DATA_PATH


def bronze_transform(data):

    # Remove rows with missing salary
    data = data.dropna(subset=["salary"])

    # Normalize job titles
    data["job_title"] = data["job_title"].str.strip().str.title()

    # Convert posted_date to datetime
    data["posted_date"] = pd.to_datetime(data["posted_date"])

    # Save clean data
    data.to_csv(CLEAN_DATA_PATH, index=False)

    return data