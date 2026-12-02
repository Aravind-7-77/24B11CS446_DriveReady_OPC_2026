from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, MENU, save_order


MenuItem = Literal[
    "Chicken Biryani",
    "Veg Biryani",
    "Paneer Butter Masala",
    "Fried Rice",
    "Butter Naan",
]


class OrderItem(BaseModel):
    item: MenuItem = Field(description="Exact item name from the Foodie's Hub menu")
    qty: int = Field(description="Quantity ordered", ge=1)


class RestaurantOrder(BaseModel):
    """A takeaway order placed by a Foodie's Hub customer."""

    name: str = Field(description="Customer's name")
    items: list[OrderItem] = Field(
        description="All menu items and quantities in the customer's order",
        min_length=1,
    )
    pickup_time: str = Field(
        description="Pickup date and time exactly as stated by the customer"
    )


class FoodiesHubState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(RestaurantOrder)


def sales(state: FoodiesHubState) -> dict:
    """Sales & Support: understand the customer's message and draft the order."""
    instructions = """
    You are extracting a takeaway order for Foodie's Hub, a South Indian
    restaurant. The customer may write in English or Telugu. Understand both.
    Extract the customer's name, every menu item with its quantity, and the
    pickup date/time as stated. Do not invent missing details or menu items.
    Use only these exact menu item names:
    Chicken Biryani, Veg Biryani, Paneer Butter Masala, Fried Rice, Butter Naan.
    The restaurant currently accepts takeaway orders only.
    Customer message:
    """
    order = extractor.invoke(instructions + "\n" + state["message"])
    order_data = order.model_dump()
    total = sum(MENU[item["item"]] * item["qty"] for item in order_data["items"])
    return {"order": {**order_data, "total": total}}


def owner_approval(state: FoodiesHubState) -> dict:
    """Pause the workflow until the restaurant owner approves or rejects."""
    decision = interrupt(
        {"question": "Approve this Foodie's Hub takeaway order?",
         "order": state["order"]}
    )
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def operations(state: FoodiesHubState) -> dict:
    """Operations: save the order only after owner approval."""
    order = state["order"]
    save_order(order)
    items = ", ".join(
        f"{item['qty']} x {item['item']}" for item in order["items"]
    )
    return {
        "reply": (
            f"Order confirmed, {order['name']}! {items}. "
            f"Pickup: {order['pickup_time']}. Total: Rs {order['total']}."
        )
    }


def decline(state: FoodiesHubState) -> dict:
    return {
        "reply": (
            "Your order has not been confirmed. "
            "Foodie's Hub staff will contact you if needed."
        )
    }


def after_approval(state: FoodiesHubState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(FoodiesHubState)
builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"},
)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())
