import uuid
from langgraph.types import Command
from graph import graph


def format_order(order: dict) -> str:
    items = ", ".join(
        f"{item['qty']} x {item['item']}" for item in order["items"]
    )
    return (
        f"{order['name']} · {items} · "
        f"Pickup: {order['pickup_time']} · Rs {order['total']}"
    )


while True:
    msg = input("\nFoodie's Hub customer (or 'quit'): ").strip()

    if msg.lower() == "quit":
        break

    # One thread per order so an approval resumes the correct order.
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}

    try:
        result = graph.invoke({"message": msg}, config)

        if "__interrupt__" in result:
            order = result["__interrupt__"][0].value["order"]
            print(f"\nOWNER APPROVAL REQUIRED: {format_order(order)}")
            answer = input("Approve this takeaway order? (yes/no): ").strip()
            result = graph.invoke(Command(resume=answer), config)

        print("Foodie's Hub Bot:", result["reply"])

    except Exception as e:
        print(
            "Foodie's Hub Bot: Sorry, I couldn't prepare that order. "
            "Please provide your name, menu items, quantities, and pickup time."
        )
        print("(error:", e, ")")
