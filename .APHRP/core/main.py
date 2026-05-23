import pandas as pd
from etl.extract import load_excel
from etl.validate import validate_data
from etl.transform import transform_data
from etl.load import upload_to_dhis2
from etl.report import generate_report
from database.db import engine
INPUT_FILE = "data/raw/monthly_surveillance_report.xlsx"
print("Starting ETL Pipeline...")
# =========================
# EXTRACT
# =========================
print("Loading Excel file...")
raw_df = load_excel(INPUT_FILE)