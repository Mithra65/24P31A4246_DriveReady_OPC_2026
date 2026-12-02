
import json
import logging

from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from tools import llm

from agents import (
    sales,
    marketing,
    owner_approval,
    operations,
    decline
)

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

    next: Literal[
        "marketing",
        "sales",
        "operations",
        "FINISH"
    ]

    reason: str = Field(
        description="One short reason for this decision"
    )


SUPERVISOR_PROMPT = """
You are the Supervisor of the Mithra Vastras AI team.

You manage three agents:

1. Sales and Support:
Handles customer enquiries, product information,
prices and order collection.

2. Marketing:
Creates Instagram captions, product descriptions
and promotional drafts for the owner.

3. Operations:
Saves owner-approved orders and generates invoices.

Routing rules:

- If the OWNER asks for an Instagram post or promotional content,
  choose marketing.

- If a CUSTOMER asks about products, prices, colours,
  availability or orders, choose sales.

- If a complete order exists and has not been processed,
  choose operations. The graph will first request owner approval.

- If the request has already been handled,
  choose FINISH.

Never allow an order to be saved without owner approval.
Each worker should act at most once for the same request.
"""


decider = llm.with_structured_output(Decision)


def supervisor(state: TeamState) -> dict:

    done = state.get("done", [])

    if "approved" in state:
        nxt, why = "FINISH", "Order handled"

    elif "marketing" in done:
        nxt, why = "FINISH", "Marketing draft completed"

    elif "sales" in done and not state.get("order"):
        nxt, why = "FINISH", "Customer enquiry answered"

    else:

        summary = {
            "message": state["message"],
            "done": done,
            "has_order": "order" in state
        }

        d = decider.invoke([
            ("system", SUPERVISOR_PROMPT),
            ("human", json.dumps(summary))
        ])

        nxt, why = d.next, d.reason

    log.info("supervisor -> %s (%s)", nxt, why)

    return {"next": nxt}


def route(state: TeamState) -> str:
    return state["next"]


def after_approval(state: TeamState) -> str:

    return (
        "operations"
        if state["approved"]
        else "decline"
    )


builder = StateGraph(TeamState)

builder.add_node("supervisor", supervisor)
builder.add_node("sales", sales)
builder.add_node("marketing", marketing)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "supervisor")

builder.add_conditional_edges(
    "supervisor",
    route,
    {
        "sales": "sales",
        "marketing": "marketing",
        "operations": "owner_approval",
        "FINISH": END
    }
)

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

for name in ["sales", "marketing", "operations", "decline"]:
    builder.add_edge(name, "supervisor")


graph = builder.compile(
    checkpointer=InMemorySaver()
)
