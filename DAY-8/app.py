import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

from team import graph


def format_order(order: dict) -> str:
    items = ", ".join(
        f"{item['qty']} x {item['item']}" for item in order["items"]
    )
    return (
        f"{order['name']} · {items} · "
        f"Pickup: {order['pickup_time']} · Rs {order['total']}"
    )


print(
    "Foodie's Hub Agent Team is running.\n"
    "Type a customer message, or start with 'Owner:' for a marketing request. "
    "Type 'quit' to stop."
)

while True:
    msg = input("\n> ").strip()

    if msg.lower() == "quit":
        break

    # Keep the same thread_id when resuming an approval interrupt.
    config = {
        "configurable": {"thread_id": str(uuid.uuid4())},
        "recursion_limit": 15,
    }

    try:
        result = graph.invoke({"message": msg, "done": []}, config)

        if "__interrupt__" in result:
            order = result["__interrupt__"][0].value["order"]
            print(f"\nOWNER APPROVAL REQUIRED: {format_order(order)}")
            answer = input("Approve this order? (yes/no): ").strip()
            result = graph.invoke(Command(resume=answer), config)

        print("Foodie's Hub Bot:", result.get("reply", "Request completed."))

    except GraphRecursionError:
        print(
            "Foodie's Hub Bot: Sorry, that took longer than expected. "
            "The owner will respond personally."
        )
    except Exception:
        logging.getLogger("team").exception("Application error")
        print("Foodie's Hub Bot: Sorry, something went wrong. Please try again.")
