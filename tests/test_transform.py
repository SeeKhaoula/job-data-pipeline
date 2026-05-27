import pandas as pd

from transform.bronze_transform import bronze_transform

from config.paths import CLEAN_DATA_PATH



def test_bronze_transform():

    bronze_transform()

    data = pd.read_csv(CLEAN_DATA_PATH)


    assert "salary" in data.columns

    assert data["salary"].isnull().sum() == 0