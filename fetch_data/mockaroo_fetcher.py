import pandas as pd

from config.paths import RAW_DATA_PATH



def load_raw_data():

    data = pd.read_csv(RAW_DATA_PATH)

    return data

