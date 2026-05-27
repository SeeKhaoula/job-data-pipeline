from fetch_data.mockaroo_fetcher import load_raw_data



def test_load_raw_data():

    data = load_raw_data()


    assert data is not None

    assert len(data) > 0

    assert "job_title" in data.columns