from io import BytesIO
import pandas as pd
import pytest
from combiner import combine_workbooks

def workbook(values):
    stream = BytesIO()
    pd.DataFrame({"name": values}).to_excel(stream, index=False, engine="openpyxl")
    return stream.getvalue()

def test_combines_workbooks_and_tracks_sources():
    payload, rows = combine_workbooks([("one.xlsx", workbook(["A"])), ("two.xlsx", workbook(["B"]))])
    result = pd.read_excel(BytesIO(payload))
    assert rows == 2
    assert result["name"].tolist() == ["A", "B"]
    assert result["source_file"].tolist() == ["one.xlsx", "two.xlsx"]

def test_requires_input():
    with pytest.raises(ValueError):
        combine_workbooks([])
