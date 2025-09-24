import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import yaml
from pathlib import Path
from utils.logger import get_logger
from utils.exceptions import AnalysisError

logger = get_logger(__name__)
CONFIG_PATH = Path("config/config.yaml")

def load_config() -> dict:
    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f)

def analyze():
    config = load_config()
    try:
        df = pd.read_csv(config["storage"]["clean_csv"])
        tfidf = TfidfVectorizer(max_features=500)
        vectors = tfidf.fit_transform(df["clean_content"].fillna(""))
        logger.info("TF-IDF matrix shape: %s", vectors.shape)

        sums = vectors.sum(axis=0)
        words_freq = [(word, sums[0, idx]) for word, idx in tfidf.vocabulary_.items()]
        words_freq = sorted(words_freq, key=lambda x: x[1], reverse=True)[:20]

        words, freqs = zip(*words_freq)
        
    except Exception as e:
        logger.exception("Error during analysis")
        raise AnalysisError(str(e))

if __name__ == "__main__":
    analyze()
