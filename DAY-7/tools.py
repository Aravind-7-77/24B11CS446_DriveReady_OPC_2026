import csv
import json
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # Reads GROQ_API_KEY from .env

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3,
)

# Foodie's Hub menu prices (INR per item)
MENU = {
    "Chicken Biryani": 220,
    "Veg Biryani": 160,
    "Paneer Butter Masala": 180,
    "Fried Rice": 140,
    "Butter Naan": 40,
}


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append an owner-approved takeaway order to the CSV file."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    is_new = not os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "items", "pickup_time", "total"],
        )
        if is_new:
            writer.writeheader()

        writer.writerow({
            "name": order["name"],
            "items": json.dumps(order["items"], ensure_ascii=False),
            "pickup_time": order["pickup_time"],
            "total": order["total"],
        })
