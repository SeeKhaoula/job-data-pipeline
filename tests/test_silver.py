import pandas as pd

from transform.silver_transform import silver_transform
from config.paths import SILVER_DATA_PATH


def test_silver_transform():

    silver_transform()

    data = pd.read_csv(SILVER_DATA_PATH)

    assert "salary_category" in data.columns

    assert "posted_year" in data.columns

    assert "posted_month" in data.columns

    assert "remote_status" in data.columns