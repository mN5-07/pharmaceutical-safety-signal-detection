from pathlib import Path
import pytest
import polars as pl
from polars.testing import assert_frame_equal

from src.ingestion.schemas import TABLE_SCHEMAS
from src.ingestion.loader import (
    discover_files,
    format_file_quarter,
    format_quarter,
    load_table,
    load_quarter,
    get_table_dimensions,
)


def test_format_quarter():
    assert format_quarter(2026, 3) == "2026q3"


def test_format_file_quarter():
    assert format_file_quarter(2026, 3) == "26Q3"


@pytest.mark.parametrize("bad_quarter", [0, -1, 5, 99])
def test_invalid_quarter(bad_quarter: int):
    with pytest.raises(ValueError):
        format_quarter(2026, bad_quarter)


@pytest.mark.parametrize("bad_quarter", [0, -1, 5, 99])
def test_invalid_file_quarter(bad_quarter: int):
    with pytest.raises(ValueError):
        format_file_quarter(2026, bad_quarter)


def test_discover_files():
    result = discover_files(2026, 3)
    assert len(result) == 7
    assert set(result.keys()) == {
        "demographics",
        "drug",
        "indications",
        "outcomes",
        "reactions",
        "reporters",
        "therapy",
    }
    for path in result.values():
        assert isinstance(path, Path)
        assert path.is_file()


def test_discover_missing_files():
    with pytest.raises(FileNotFoundError):
        discover_files(1999, 1)


def test_load_table(tmp_path):
    path = tmp_path / "sample.txt"

    path.write_text(
        "primaryid$caseid\n"
        "101$1001\n"
        "102$1002\n",
        encoding="utf-8",
    )

    result = load_table(path)

    assert isinstance(result, pl.LazyFrame)

    df = result.collect()

    assert df.columns == ["primaryid", "caseid"]
    assert df.shape == (2, 2)
    assert df["primaryid"].to_list() == [101, 102]
    assert df["caseid"].to_list() == [1001, 1002]


def test_load_quarter():
    tables = load_quarter(2026, 3)
    assert len(tables) == 7
    for table_name, lazy_frame in tables.items():
        assert isinstance(lazy_frame, pl.LazyFrame)
        assert lazy_frame.collect_schema() is not None


def test_get_table_dimensions_single_lazyframe() -> None:
    sample = pl.LazyFrame(
        {
            "primaryid": [101, 102, 103],
            "caseid": [1001, 1002, 1003],
        }
    )

    result = get_table_dimensions({"demo": sample})

    expected = pl.DataFrame(
        {
            "table_name": ["demo"],
            "row_count": [3],
            "column_count": [2],
        }
    )

    assert isinstance(result, pl.DataFrame)
    assert_frame_equal(result, expected)


def test_schema_mapping():
    expected_tables = {
        "demographics",
        "drug",
        "indications",
        "outcomes",
        "reactions",
        "reporters",
        "therapy",
    }

    assert set(TABLE_SCHEMAS.keys()) == expected_tables


def test_load_table_schema_override(tmp_path):
    path = tmp_path / "sample.txt"

    path.write_text(
        "primaryid$caseid\n"
        "101$1001\n"
        "102$1002\n",
        encoding="utf-8",
    )

    schema = {
        "primaryid": pl.Int32,
        "caseid": pl.String,
    }

    df = load_table(path, schema=schema).collect()

    assert df.schema["primaryid"] == pl.Int32
    assert df.schema["caseid"] == pl.String
    assert df["caseid"].to_list() == ["1001", "1002"]


def test_load_table_string_identifier(tmp_path):
    path = tmp_path / "sample.txt"

    path.write_text(
        "nda_num\n"
        "001234\n"
        "000567\n",
        encoding="utf-8",
    )

    schema = {"nda_num": pl.String}
    df = load_table(path, schema=schema).collect()

    assert df["nda_num"].to_list() == [
        "001234",
        "000567",
    ]


def test_load_table_partial_dates(tmp_path):
    path = tmp_path / "sample.txt"

    path.write_text(
        "primaryid$event_dt\n"
        "101$20260915\n"
        "102$202609\n"
        "103$2026\n"
        "104$\n",
        encoding="utf-8",
    )

    schema = {"event_dt": pl.String}
    df = load_table(path, schema=schema).collect()

    assert df["event_dt"].to_list() == [
        "20260915",
        "202609",
        "2026",
        None,
    ]


def test_load_quarter_schemas():
    tables = load_quarter(2026, 3)

    assert set(tables) == set(TABLE_SCHEMAS)

    for table_name, lazy_frame in tables.items():
        actual = lazy_frame.collect_schema()
        expected = TABLE_SCHEMAS[table_name]

        assert dict(actual) == expected


def test_load_table_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_table(tmp_path / "nonexistent.txt")