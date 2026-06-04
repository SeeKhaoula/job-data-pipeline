import pandas as pd

from config.paths import (
    SILVER_DATA_PATH,
    JOBS_BY_MONTH_PATH,
    REMOTE_VS_ONSITE_PATH,
    AVERAGE_SALARY_PATH
)


def jobs_by_month(data):

    return (
        data.groupby("posted_month")
        .size()
        .reset_index(name="total_jobs")
    )


def remote_vs_onsite(data):

    return (
        data.groupby("remote_status")
        .size()
        .reset_index(name="total_jobs")
    )


def average_salary_by_job(data):

    return (
        data.groupby("job_title")["salary"]
        .mean()
        .reset_index(name="average_salary")
    )


def gold_transform():

    data = pd.read_csv(SILVER_DATA_PATH)

    jobs_month_df = jobs_by_month(data)

    remote_df = remote_vs_onsite(data)

    salary_df = average_salary_by_job(data)

    jobs_month_df.to_csv(
        JOBS_BY_MONTH_PATH,
        index=False
    )

    remote_df.to_csv(
        REMOTE_VS_ONSITE_PATH,
        index=False
    )

    salary_df.to_csv(
        AVERAGE_SALARY_PATH,
        index=False
    )

    return {
        "jobs_by_month": jobs_month_df,
        "remote_vs_onsite": remote_df,
        "average_salary": salary_df
    }