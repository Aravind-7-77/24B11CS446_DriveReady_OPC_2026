import logging
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import llm, MENU, get_price, search_faq, save_order

log = logging.getLogger("team")

MenuItem = Literal[
    "Chicken Biryani",
    "Veg Biryani",
    "Paneer Butter Masala",
    "Fried Rice",
    "Butter Naan",
]


class OrderItem(BaseModel):
    item: MenuItem = Field(description="Exact Foodie's Hub menu item")
    qty: int = Field(description="Quantity ordered", ge=1)


class Order(BaseModel):
    name: str = Field(description="Customer's name")
    items: list[OrderItem] = Field(
        description="All requested menu items and quantities",
        min_length=1,
    )
    pickup_time: str = Field(
        description="Pickup date and time exactly as stated by the customer"
    )


class OrderCheck(BaseModel):
    complete: bool = Field(
        description="True only if customer name, at least one menu item, "
                    "quantity for every item, and pickup date/time are provided"
    )
    order: Optional[Order] = Field(
        default=None,
        description="Provide the structured order only when complete is true",
    )


SALES_PROMPT = """You are Sales & Customer Support for Foodie's Hub, a South Indian
restaurant. You can understand and respond in English or Telugu.

Use get_price for menu price calculations and search_faq for verified business
facts. Never invent menu items, prices, opening hours, delivery, payment,
cancellation, or other policies.

Foodie's Hub's confirmed menu:
- Chicken Biryani: Rs 220
- Veg Biryani: Rs 160
- Paneer Butter Masala: Rs 180
- Fried Rice: Rs 140
- Butter Naan: Rs 40

Foodie's Hub currently accepts TAKEAWAY orders only.
If a customer wants to place an order, collect:
1. Customer name
2. Every menu item and its quantity
3. Pickup date and time

Ask only for missing information. When all information is available, state the
calculated total and tell the customer the order is pending owner confirmation.
Keep each response under 80 words. Do not claim an order is confirmed before
owner approval.
"""

sales_agent = create_agent(
    model=llm,
    tools=[get_price, search_faq],
    system_prompt=SALES_PROMPT,
)
checker = llm.with_structured_output(OrderCheck)


def sales(state: dict) -> dict:
    """Sales & Support: answer questions or collect a complete takeaway order."""
    result = sales_agent.invoke({
        "messages": [{"role": "user", "content": state["message"]}]
    })
    reply = result["messages"][-1].content
    update = {
        "reply": reply,
        "done": state.get("done", []) + ["sales"],
    }

    # Check the current customer message for a complete order.
    check_prompt = (
        "Extract a Foodie's Hub takeaway order from this message. "
        "The customer may write in English or Telugu. "
        "Do not invent missing fields. Use only the exact menu item names "
        "Chicken Biryani, Veg Biryani, Paneer Butter Masala, Fried Rice, "
        "Butter Naan. A complete order needs customer name, item(s), "
        "quantity for each item, and pickup date/time.\n\n"
        f"Customer message: {state['message']}"
    )
    check = checker.invoke(check_prompt)

    if check.complete and check.order:
        order = check.order.model_dump()
        order["total"] = sum(
            MENU[item["item"]] * item["qty"] for item in order["items"]
        )
        update["order"] = order
        update["reply"] = (
            f"Your order total is Rs {order['total']}. "
            "It is pending confirmation from the Foodie's Hub owner."
        )

    log.info("sales: complete_order=%s", "order" in update)
    return update


def marketing(state: dict) -> dict:
    """Marketing: draft a social media post for the owner to review."""
    post = llm.invoke([
        (
            "system",
            "You write short, engaging Instagram posts for Foodie's Hub, a "
            "South Indian restaurant. The menu includes Chicken Biryani, "
            "Veg Biryani, Paneer Butter Masala, Fried Rice and Butter Naan. "
            "Mention takeaway ordering only. Never invent prices, discounts, "
            "offers, opening hours, delivery, or availability. Keep it under "
            "40 words. The owner will review the draft before publishing.",
        ),
        ("human", state["message"]),
    ]).content

    log.info("marketing: draft post written")
    return {
        "post": post,
        "reply": "Draft social media post for your review:\n" + post,
        "done": state.get("done", []) + ["marketing"],
    }


def owner_approval(state: dict) -> dict:
    """Pause until the owner approves or rejects the complete order."""
    decision = interrupt({
        "question": "Approve this Foodie's Hub takeaway order?",
        "order": state["order"],
    })
    approved = str(decision).strip().lower() in ("yes", "y")
    log.info("owner_approval: approved=%s", approved)
    return {"approved": approved}


def operations(state: dict) -> dict:
    """Operations: save an approved order and prepare its invoice."""
    order = state["order"]
    save_order(order)

    item_lines = "\n".join(
        f"{item['qty']} x {item['item']}" for item in order["items"]
    )
    invoice = (
        f"INVOICE · Foodie's Hub\n"
        f"Customer: {order['name']}\n"
        f"{item_lines}\n"
        f"Pickup: {order['pickup_time']}\n"
        f"Total: Rs {order['total']}"
    )
    log.info("operations: approved order saved; total=%s", order["total"])

    return {
        "invoice": invoice,
        "reply": f"Your order is confirmed, {order['name']}!\n{invoice}",
        "done": state.get("done", []) + ["operations"],
    }


def decline(state: dict) -> dict:
    log.info("decline: owner rejected the order")
    return {
        "reply": (
            "Foodie's Hub cannot confirm this order at the moment. "
            "The team will contact you if needed."
        )
    }
