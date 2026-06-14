import os
import sys
from datetime import datetime

import pandas as pd


RAW_PATH = os.path.join("data", "raw", "global_superstore.csv")
PROCESSED_PATH = os.path.join(
    "data", "processed", "cleaned_global_superstore.csv"
)


def _ensure_input_output_dirs() -> None:
    os.makedirs(os.path.dirname(RAW_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(PROCESSED_PATH), exist_ok=True)


def _standardize_column_names(columns):
    # Trim whitespace, lowercase, replace spaces/dashes with underscores, collapse multiple underscores.
    new_cols = []
    for c in columns:
        c = "" if c is None else str(c)
        c = c.strip().lower()
        for ch in [" ", "-", "/", "\\", "."]:
            c = c.replace(ch, "_")
        while "__" in c:
            c = c.replace("__", "_")
        new_cols.append(c)
    # Ensure uniqueness
    seen = {}
    unique_cols = []
    for c in new_cols:
        if c not in seen:
            seen[c] = 1
            unique_cols.append(c)
        else:
            seen[c] += 1
            unique_cols.append(f"{c}_{seen[c]}")
    return unique_cols


def _clean_text_series(s: pd.Series) -> pd.Series:
    # Only strip string-like values; keep NaNs.
    if s.dtype == "object" or pd.api.types.is_string_dtype(s.dtype):
        return s.apply(lambda x: x.strip() if isinstance(x, str) else x)
    return s


def load_and_clean_dataset(raw_path: str = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(raw_path)

    print("✅ Dataset loaded successfully")
    print(f"📌 Original Shape: {df.shape[0]} rows, {df.shape[1]} columns")

    # Fix column names
    df.columns = _standardize_column_names(df.columns)

    # Handle missing values
    # - For numeric columns: coerce later, then fill with median
    # - For datetime: use NaT -> can be left; but to be safe, keep as NaT
    # - For text/object: fill with empty string
    df = df.copy()

    # Convert date columns into proper datetime format
    # Heuristic: columns containing 'date' or ending with '_at'
    date_cols = [c for c in df.columns if "date" in c or c.endswith("_at")]
    for c in date_cols:
        df[c] = pd.to_datetime(df[c], errors="coerce")

    # Convert numeric columns correctly
    # Heuristic: columns not date and whose name contains numeric-like tokens
    # plus columns with actual numeric-looking values.
    for c in df.columns:
        if c in date_cols:
            continue

        # Try numeric conversion only if it looks like it may be numeric.
        # We attempt conversion with errors='coerce' and then decide if it improved.
        before_nonnull = df[c].notna().sum()
        converted = pd.to_numeric(df[c], errors="coerce")
        after_nonnull = converted.notna().sum()

        # If conversion created a lot of non-nulls compared to original, keep it.
        if before_nonnull > 0 and after_nonnull >= max(1, int(0.6 * before_nonnull)):
            df[c] = converted

    # Remove unwanted spaces in text columns
    for c in df.columns:
        df[c] = _clean_text_series(df[c])

    print("✅ Missing values handled")

    # Fill missing values after types are mostly fixed
    numeric_cols = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]
    text_cols = [c for c in df.columns if c not in numeric_cols and c not in date_cols]

    for c in numeric_cols:
        median_val = df[c].median(skipna=True)
        if pd.notna(median_val):
            df[c] = df[c].fillna(median_val)

    for c in text_cols:
        df[c] = df[c].fillna("")

    # Remove duplicate rows
    before = df.shape[0]
    df = df.drop_duplicates()
    removed = before - df.shape[0]
    print("✅ Duplicate rows removed" + (f" (removed {removed} duplicates)" if removed else ""))

    print("✅ Date columns converted")
    print("✅ Data types fixed")

    return df


def main() -> None:
    _ensure_input_output_dirs()

    # Provide a helpful message if the input doesn't exist.
    if not os.path.exists(RAW_PATH):
        print(
            f"Input CSV not found at: {RAW_PATH}\n"
            "A sample dataset should be placed there (data/raw/global_superstore.csv)."
        )
        sys.exit(1)

    df_clean = load_and_clean_dataset(RAW_PATH)

    df_clean.to_csv(PROCESSED_PATH, index=False)
    print("✅ Cleaned dataset saved successfully")
    print(f"📁 Output file: {PROCESSED_PATH}")


if __name__ == "__main__":
    main()

