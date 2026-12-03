import json
import logging
from typing import Literal

from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agents import sales, marketing, owner_approval, operations, decline

log = logging.getLogger("team")


class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


class Decision(BaseModel):
    next: Literal["marketing", "sales", "FINISH"]
    reason: str = Field(description="One short reason")


SUPERVISOR_PROMPT = """You supervise the Foodie's Hub agent team.

Choose exactly one next worker:
- marketing: the OWNER asks for an Instagram post, promotion draft, caption,
  or marketing content. Owner requests begin with 'Owner:'.
- sales: a CUSTOMER asks about the restaurant, menu, prices, takeaway, or wants
  to place an order.
- FINISH: the request has already been handled.

Do not route directly to operations. A complete order must pass through the
owner_approval node before operations can save it.
Each worker should act at most once per request.
"""


def supervisor(state: TeamState) -> dict:
    done = state.get("done", [])

    # A completed approval/decline or completed operation ends this request.
    if "approved" in state or "operations" in done:
        nxt, why = "FINISH", "order processing completed"
    elif "decline" in done or "marketing" in done:
        nxt, why = "FINISH", "request completed"
    elif "sales" in done:
        nxt, why = "FINISH", "customer support response completed"
    else:
        message = state.get("message", "")
        # Deterministic owner prefix avoids relying on the LLM for this signal.
        if message.lower().startswith("owner:"):
            nxt, why = "marketing", "owner requested marketing content"
        else:
            nxt, why = "sales", "customer support or order request"

    log.info("supervisor -> %s (%s)", nxt, why)
    return {"next": nxt}


def route(state: TeamState) -> str:
    return state["next"]


def after_approval(state: TeamState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(TeamState)

for name, fn in [
    ("supervisor", supervisor),
    ("sales", sales),
    ("marketing", marketing),
    ("owner_approval", owner_approval),
    ("operations", operations),
    ("decline", decline),
]:
    builder.add_node(name, fn)

builder.add_edge(START, "supervisor")
builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "FINISH": END,
    },
)

# If sales extracted a complete order, require owner approval.
def after_sales(state: TeamState) -> str:
    return "owner_approval" if "order" in state else "supervisor"


builder.add_conditional_edges(
    "sales",
    after_sales,
    {"owner_approval": "owner_approval", "supervisor": "supervisor"},
)

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"},
)

builder.add_edge("marketing", END)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

# Persistent across invocations while the process is running.
# For restart-safe persistence, configure a durable database checkpointer.
graph = builder.compile(checkpointer=InMemorySaver())
