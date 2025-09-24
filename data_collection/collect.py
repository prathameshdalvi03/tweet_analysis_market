import snscrape.modules.twitter as sntwitter
import pandas as pd
import yaml
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))
from pathlib import Path
from utils.logger import get_logger
from utils.exceptions import DataCollectionError

logger = get_logger(__name__)

CONFIG_PATH = Path("config/config.yaml")

def load_config() -> dict:
    with open(CONFIG_PATH, "r") as f:
        return yaml.safe_load(f)

def collect_tweets(limit: int = 2000) -> pd.DataFrame:
    """Collect tweets from Twitter using snscrape."""
    config = load_config()
    query = config["twitter"]["query"]
    tweets = []

    try:
        for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
            if i >= limit:
                break
            tweets.append({
                "username": tweet.user.username,
                "timestamp": tweet.date.isoformat(),
                "content": tweet.content,
                "likes": tweet.likeCount,
                "retweets": tweet.retweetCount,
                "hashtags": [h for h in tweet.hashtags] if tweet.hashtags else []
            })
    except Exception as e:
        logger.exception("Error while collecting tweets")
        raise DataCollectionError(str(e))

    df = pd.DataFrame(tweets)
    logger.info("Collected %s tweets", len(df))
    return df

if __name__ == "__main__":
    config = load_config()
    df = collect_tweets(limit=config["twitter"]["limit"])
    df.to_csv(config["storage"]["raw_csv"], index=False)
