from pathlib import Path

SEED = 42
DATA_DIR = Path("data")
CATEGORIES = ["Electronics", "Home_and_Kitchen"]
TOP_N_TOTAL = 20
MIN_NEGATIVE_REVIEWS = 200
NO_PAGE_ASINS = [
    "B01MTY7MSK",
    "B0BLVYRWTX",
    "B0BXM1MVWN",
    "B09P51VL9Z",
    "B09RNB69M1",
    "B0BS3SXB93",
]
SAMPLE_SIZE = 20_000
SHUFFLE_BUFFER = 10_000
DATASET_URL = "hf://datasets/McAuley-Lab/Amazon-Reviews-2023/raw"
REVIEW_COLUMNS = ["rating", "title", "text", "asin", "parent_asin", "user_id", "timestamp", "helpful_vote", "verified_purchase"]

REVIEWS_PER_SUMMARY = 100
MAX_WORDS_PER_REVIEW = 200
MODEL_NAME = "Qwen/Qwen2.5-7B-Instruct"
SUMMARY_INSTRUCTIONS = "Summarize what customers say about this product in one short paragraph."
MAX_SUMMARY_LENGTH = 250
SUMMARIES_PATH = DATA_DIR / f"summaries_qwen_{REVIEWS_PER_SUMMARY}_ratio_live.parquet"

REVIEW_MIXES = ["no_bad", "real_ratio"]
SEEDS = [42, 43, 44]
SENTIMENT_MODEL = "nlptown/bert-base-multilingual-uncased-sentiment"
SENTIMENT_PATH = DATA_DIR / f"sentiment_{REVIEWS_PER_SUMMARY}_ratio_live.parquet"

AMAZON_SUMMARIES_PATH = DATA_DIR / "amazon_summaries.txt"
AMAZON_SKIP_WORDS = ["", "NA", "N/A", "UNAVAILABLE", "NO SUMMARY"]
AMAZON_SENTIMENT_PATH = DATA_DIR / "amazon_sentiment.parquet"
CHART_PATH = DATA_DIR / "sentiment_chart.png"
