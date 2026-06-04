import pandas as pd

from fetch_data.mockaroo_fetcher import load_raw_data
from transform.bronze_transform import bronze_transform
from config.paths import CLEAN_DATA_PATH


def test_bronze_transform():

    data = load_raw_data()

    bronze_transform(data)

    data = pd.read_csv(CLEAN_DATA_PATH)

    assert "salary" in data.columns

    assert data["salary"].isnull().sum() == 0