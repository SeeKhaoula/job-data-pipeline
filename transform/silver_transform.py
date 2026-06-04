
import pandas as pd

import pandas as pd

from config.paths import CLEAN_DATA_PATH
from config.paths import SILVER_DATA_PATH


def remove_duplicates(data):

    return data.drop_duplicates()


def add_salary_category(data):

    def get_salary_category(salary):

        if salary < 5000:
            return "Low"

        elif salary < 7000:
            return "Medium"

        else:
            return "High"

    data["salary_category"] = data["salary"].apply(get_salary_category)

    return data


def add_date_features(data):

    data["posted_date"] = pd.to_datetime(data["posted_date"])

    data["posted_year"] = data["posted_date"].dt.year

    data["posted_month"] = data["posted_date"].dt.month

    return data


def add_remote_status(data):

    data["remote_status"] = data["remote"].map({
        True: "Remote",
        False: "On-Site"
    })

    return data


def silver_transform():

    # Read clean data
    data = pd.read_csv(CLEAN_DATA_PATH)

    # Transformations
    data = remove_duplicates(data)

    data = add_salary_category(data)

    data = add_date_features(data)

    data = add_remote_status(data)

    # Save silver data
    data.to_csv(SILVER_DATA_PATH, index=False)

    return data