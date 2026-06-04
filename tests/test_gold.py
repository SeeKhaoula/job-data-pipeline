import pandas as pd

from transform.gold_transform import gold_transform

from config.paths import (
    JOBS_BY_MONTH_PATH,
    REMOTE_VS_ONSITE_PATH,
    AVERAGE_SALARY_PATH
)


def test_gold_transform():

    gold_transform()

    jobs_month = pd.read_csv(JOBS_BY_MONTH_PATH)

    remote = pd.read_csv(REMOTE_VS_ONSITE_PATH)

    salary = pd.read_csv(AVERAGE_SALARY_PATH)

    assert not jobs_month.empty

    assert not remote.empty

    assert not salary.empty