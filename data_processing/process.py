import pandas as pd
import yaml
from pathlib import Path
from utils.logger import get_logger
from utils.helpers import clean_text
from utils.exceptions import DataProcessingError

logger = get_logger(__name__)
CONFIG_PATH = Path("config/config.yaml")

def load_config() -> dict:
    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f)

def process_data():
    config = load_config()
    try:
        df = pd.read_csv(config["storage"]["raw_csv"])
        df.drop_duplicates(subset=["content"], inplace=True)
        df["clean_content"] = df["content"].astype(str).apply(clean_text)
    except Exception as e:
        logger.exception("Error during processing")
        raise DataProcessingError(str(e))

    logger.info("Processed %s unique tweets", len(df))
    df.to_csv(config["storage"]["clean_csv"], index=False)

if __name__ == "__main__":
    process_data()
