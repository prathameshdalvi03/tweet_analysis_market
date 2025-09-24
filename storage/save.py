import pandas as pd
import pyarrow.parquet as pq
import pyarrow as pa
import yaml
from pathlib import Path
from utils.logger import get_logger
from utils.exceptions import DataStorageError

logger = get_logger(__name__)
CONFIG_PATH = Path("config/config.yaml")

def load_config() -> dict:
    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f)

def save_data():
    config = load_config()
    try:
        df = pd.read_csv(config["storage"]["clean_csv"])
        table = pa.Table.from_pandas(df)
        pq.write_table(table, config["storage"]["parquet"])
    except Exception as e:
        logger.exception("Error saving data")
        raise DataStorageError(str(e))

    logger.info("Saved cleaned data to Parquet")

if __name__ == "__main__":
    save_data()
