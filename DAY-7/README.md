# Foodie's Hub — Day 7 Agentic AI Order Workflow

This adapts the bakery order-approval example to Foodie's Hub, a South Indian
restaurant.

## Workflow
1. Customer sends a takeaway order in English or Telugu.
2. The LLM extracts the customer's name, all menu items, quantities, and pickup time.
3. The agent calculates the total from the menu prices.
4. LangGraph pauses and asks the owner to approve or reject the order.
5. Only approved orders are appended to `data/orders.csv`.

## Menu (INR)
- Chicken Biryani — ₹220
- Veg Biryani — ₹160
- Paneer Butter Masala — ₹180
- Fried Rice — ₹140
- Butter Naan — ₹40

## Setup
Install the project's required packages (`langgraph`, `langchain-groq`,
`pydantic`, `python-dotenv`, and `typing-extensions`), set `GROQ_API_KEY`
in a `.env` file, then run:

```bash
python app.py
```

Orders are takeaway only. Pickup date/time is stored as the customer states it.
The sample `orders.csv` contains illustrative rows; use a fresh file for a
real run. The sample `test.csv` contains example FAQ/order prompts and expected
keywords, not an automated test runner.
