"""
data_loader.py
Functions to load and clean the WHO Life Expectancy dataset.
"""
import pandas as pd
import numpy as np

RAW_PATH = "data/raw/Life_Expectancy_Raw.csv"
PROCESSED_PATH = "data/processed/life_expectancy_model_ready.csv"


def load_raw(path: str = RAW_PATH) -> pd.DataFrame:
    """Load the raw Kaggle CSV."""
    return pd.read_csv(path)


def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Strip whitespace and standardize column names to snake_case."""
    df.columns = [c.strip() for c in df.columns]
    df = df.rename(columns={
        "Country": "country", "Year": "year", "Status": "status",
        "Life expectancy": "life_expectancy", "Adult Mortality": "adult_mortality",
        "infant deaths": "infant_deaths", "Alcohol": "alcohol",
        "percentage expenditure": "pct_expenditure", "Hepatitis B": "hepatitis_b",
        "Measles": "measles", "BMI": "bmi", "under-five deaths": "under_five_deaths",
        "Polio": "polio", "Total expenditure": "total_expenditure",
        "Diphtheria": "diphtheria", "HIV/AIDS": "hiv_aids", "GDP": "gdp",
        "Population": "population", "thinness  1-19 years": "thinness_10_19",
        "thinness 5-9 years": "thinness_5_9",
        "Income composition of resources": "income_composition",
        "Schooling": "schooling",
    })
    return df


def handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleaning steps (see report Methodology for full justification):
    - drop rows missing the target (life_expectancy)
    - drop 'population' (22% missing, weak theoretical relevance)
    - treat disguised zeros in schooling/income_composition as missing
    - impute via country-median where a country has SOME data for a column
    - DROP rows for countries with ZERO data for a column across all years
      (rather than fabricate values via a global median - see report
      Methodology/Limitations for justification: 34 countries / 544 rows
      affected, ~18.6% of data)
    """
    df = df.dropna(subset=["life_expectancy"])
    if "population" in df.columns:
        df = df.drop(columns=["population"])
    df["schooling"] = df["schooling"].replace(0, np.nan)
    df["income_composition"] = df["income_composition"].replace(0, np.nan)

    numeric_cols = df.select_dtypes(include=[np.number]).columns.drop(["year"])

    # Step 1: country-median imputation (fine - uses real within-country data)
    for col in numeric_cols:
        df[col] = df.groupby("country")[col].transform(lambda x: x.fillna(x.median()))

    # Step 2: drop rows still missing (these are whole-country-missing cases -
    # no real data existed for that country/column at all)
    df = df.dropna(subset=numeric_cols)

    return df


def load_clean(raw_path: str = RAW_PATH) -> pd.DataFrame:
    """Full pipeline: load raw -> clean columns -> handle missing."""
    df = load_raw(raw_path)
    df = clean_columns(df)
    df = handle_missing(df)
    return df
    