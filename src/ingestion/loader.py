from pathlib import Path
import polars as pl

from src.config import FDA_DELIMITER, RAW_DIR, TABLE_PREFIXES
from src.ingestion.schemas import TABLE_SCHEMAS


def format_quarter(year: int, quarter: int) -> str:
    """Format year and quarter as e.g. '2026q3' for directory names."""
    if quarter not in (1, 2, 3, 4):
        raise ValueError(f"Invalid quarter: {quarter}. Must be 1, 2, 3, or 4.")
    return f"{year}q{quarter}"


def format_file_quarter(year: int, quarter: int) -> str:
    """Format two-digit year and quarter as e.g. '26Q3' for FAERS filenames."""
    if quarter not in (1, 2, 3, 4):
        raise ValueError(f"Invalid quarter: {quarter}. Must be 1, 2, 3, or 4.")
    return f"{year % 100:02d}Q{quarter}"


def discover_files(year: int, quarter: int) -> dict[str, Path]:
    """
    Functionality Checklist:
        1. Determine the appropriate quarterly directory.
        2. Generate the expected filenames.
        3. Verify that all seven files exist.
        4. Return a dictionary mapping table names to file paths.
        5. Raise FileNotFoundError if a required file is missing.
    """
    folder_quarter = format_quarter(year, quarter)
    file_quarter = format_file_quarter(year, quarter)
    directory = RAW_DIR / folder_quarter

    files = {
        table: directory / f"{prefix}{file_quarter}.txt" for table, prefix in TABLE_PREFIXES.items()
    }

    missing_files = [path for path in files.values() if not path.is_file()]
    if missing_files:
        missing = ", ".join(str(path) for path in missing_files)
        raise FileNotFoundError(f"Missing required files: {missing}")

    return files


def load_table(
    path: Path,
    schema: dict[str, type[pl.DataType] | pl.DataType] | None = None,
) -> pl.LazyFrame:
    """
    Requirements:
        - Accept a file path.
        - Verify that the path points to a file.
        - Use pl.scan_csv() rather than pl.read_csv().
        - Use FDA_DELIMITER from config.py.
        - Treat the first row as the header.
        - Return a LazyFrame.
        - Do not call .collect() inside the function.
        - Do not perform cleaning or transformations yet.
    """
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    return pl.scan_csv(
        source=path,
        separator=FDA_DELIMITER,
        has_header=True,
        schema_overrides=schema,
    )


def load_quarter(year: int, quarter: int) -> dict[str, pl.LazyFrame]:
    """
    Requirements:
        - Reuse your existing discover_files() function.
        - Iterate through the returned dictionary.
        - Call load_table() for each file.
        - Preserve the descriptive table names.
        - Return a dictionary containing seven LazyFrames.
    """
    files = discover_files(year, quarter)
    return {table: load_table(path, schema=TABLE_SCHEMAS[table]) for table, path in files.items()}


def get_table_dimensions(tables: dict[str, pl.LazyFrame]) -> pl.DataFrame:
    """
    Requirements:
        - Return a single DataFrame containing the table name, row count, and column count for each table.
    """
    dimensions = []
    for table_name, lazy_frame in tables.items():
        row_count = lazy_frame.select(pl.len()).collect().item()
        col_count = len(lazy_frame.collect_schema().names())
        dimensions.append((table_name, row_count, col_count))
    return pl.DataFrame(
        dimensions,
        schema=["table_name", "row_count", "column_count"],
        orient="row",
    )