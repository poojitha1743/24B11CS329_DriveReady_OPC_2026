import csv
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env
llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0.2, max_retries=3)

CATALOG = {
    "cotton t-shirt": 499,
    "denim jeans": 1299,
    "formal shirt": 999,
    "summer dress": 1499,
    "hoodie": 1199,
    "kurta": 899,
}

SIZES = ["S", "M", "L", "XL"]

ORDER_FIELDS = ["name", "item", "size", "qty", "date", "total"]


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append one approved order to the orders file."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    is_new = not os.path.exists(path) or os.path.getsize(path) == 0
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ORDER_FIELDS, extrasaction="ignore")
        if is_new:
            writer.writeheader()
        writer.writerow(order)
