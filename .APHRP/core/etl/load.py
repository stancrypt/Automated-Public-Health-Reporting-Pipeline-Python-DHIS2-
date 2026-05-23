import requests
import logging
from tenacity import retry, stop_after_attempt, wait_fixed
from config.settings import (DHIS2_BASE_URL, DHIS2_USERNAME, DHIS2_PASSWORD)


logging.basicConfig(
    filename="logs/etl.log", 
    level=logging.INFO, 
    format="%(asctime)s - %(levelname)s - %(message)s")


@retry(stop=stop_after_attempt(3), wait=wait_fixed(5))
def upload_to_dhis2(transformed_df):
    payload = {"dataValues": []}
    for _, row in transformed_df.iterrows():
            payload["dataValues"].append({"dataElement": row["data_element_id"],
            "period": str(row["period"]),
            "orgUnit": row["org_unit_id"],
            "value": int(row["value"])})

        url = f"{DHIS2_BASE_URL}/api/dataValueSets" 

        response = requests.post(
            url, json=payload, 
            auth=(DHIS2_USERNAME, DHIS2_PASSWORD), 
            headers={"Content-Type": "application/json"})

        logging.info(f"Status Code: {response.status_code}")
        logging.info(response.text)
        
        return response
