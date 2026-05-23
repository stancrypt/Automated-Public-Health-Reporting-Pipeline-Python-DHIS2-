import pandas as pd
REQUIRED_COLUMNS = [
    "facility_name",
    "period",
    "malaria_cases",
    "measles_cases"
    ]

def validate_data(df):
    errors = []
    for col in REQUIRED_COLUMNS:
    if col not in df.columns:
    errors.append(f"Missing column: {col}")
    if df["facility_name"].isnull().any():
    errors.append("Missing facility names")
    if (df["malaria_cases"] < 0).any():
    errors.append("Negative malaria cases found")
    if df.duplicated().any():
    errors.append("Duplicate rows found")
    return errors

# def validate_data(df):
#     missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
#     if missing_columns:
#         raise ValueError(f"Missing required columns: {', '.join(missing_columns)}") 
#     if df.isnull().any().any():
#         raise ValueError("Data contains missing values.")   
#     if not pd.api.types.is_numeric_dtype(df["malaria_cases"]):
#         raise ValueError("malaria_cases column must be numeric.")
#     if not pd.api.types.is_numeric_dtype(df["measles_cases"]):
#         raise ValueError("measles_cases column must be numeric.")
#     if (df["malaria_cases"] < 0).any():
#         raise ValueError("Negative values found in malaria_cases column.")
#     if (df["measles_cases"] < 0).any():
#         raise ValueError("Negative values found in measles_cases column.")
#     if df.duplicated().any():
#         raise ValueError("Duplicate rows found in the data.")


