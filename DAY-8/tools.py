import csv
import json
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import chromadb
from langchain.tools import tool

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

# Only confirmed business facts are stored here.
# Add verified opening hours and policies after the owner confirms them.
FAQS = {
    "business_type": "Foodie's Hub is a South Indian restaurant.",
    "ordering_mode": "Foodie's Hub currently accepts takeaway orders only.",
    "languages": "Customers can communicate in English or Telugu.",
    "chicken_biryani_price": "Chicken Biryani costs Rs 220 per item.",
    "veg_biryani_price": "Veg Biryani costs Rs 160 per item.",
    "paneer_butter_masala_price": "Paneer Butter Masala costs Rs 180 per item.",
    "fried_rice_price": "Fried Rice costs Rs 140 per item.",
    "butter_naan_price": "Butter Naan costs Rs 40 per item.",
}

client = chromadb.PersistentClient(path="data/chroma")
faq = client.get_or_create_collection(name="foodies_hub_faq")
faq.upsert(ids=list(FAQS.keys()), documents=list(FAQS.values()))


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append one owner-approved Foodie's Hub takeaway order."""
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


@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a menu item and quantity.

    Args:
        item: Exact menu item name, e.g. Chicken Biryani or Butter Naan.
        qty: Quantity requested by the customer.
    """
    normalized = next(
        (name for name in MENU if name.lower() == item.lower().strip()),
        None,
    )
    if normalized is None:
        return f"'{item}' is not on the menu. Available items: {', '.join(MENU)}."
    if qty < 1:
        return "Quantity must be at least 1."
    return f"{qty} x {normalized} = Rs {MENU[normalized] * qty}"


@tool
def search_faq(question: str) -> str:
    """Search Foodie's Hub's verified business facts, menu and takeaway policy.

    Use this for business or policy questions. Use get_price for exact price
    calculations. If a requested policy is not in the FAQ, say it needs owner
    confirmation rather than guessing.
    """
    results = faq.query(query_texts=[question], n_results=3)
    documents = results.get("documents", [[]])[0]
    return "\n".join(documents) if documents else (
        "That information is not confirmed in Foodie's Hub's current FAQ. "
        "Please ask the owner."
    )
