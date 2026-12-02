from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, MENU, save_order


class Order(BaseModel):
    """A clothing order taken from a customer's message."""

    name: str = Field(description="Customer's first name")

    item: Literal["saree", "kurti", "panche"] = Field(
        description="Clothing item"
    )

    qty: int = Field(description="How many", ge=1)

    date: str = Field(description="Delivery or pickup date as the customer said it")

    colour: str = Field(description="Requested colour")


class MithraState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(Order)


def sales(state: MithraState) -> dict:
    order = extractor.invoke(state["message"])

    return {
        "order": {
            **order.model_dump(),
            "total": MENU[order.item] * order.qty
        }
    }


def owner_approval(state: MithraState) -> dict:
    decision = interrupt({
        "question": "Approve this order?",
        "order": state["order"]
    })

    return {
        "approved": str(decision).strip().lower() in ("yes", "y")
    }


def operations(state: MithraState) -> dict:
    o = state["order"]

    save_order(o)

    return {
        "reply": (
            f"Confirmed, {o['name']}! "
            f"{o['qty']} x {o['item']} in {o['colour']} "
            f"for {o['date']}, Rs {o['total']}."
        )
    }


def decline(state: MithraState) -> dict:
    return {
        "reply": "Sorry, we can't confirm this order right now. The owner will contact you shortly."
    }


def after_approval(state: MithraState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(MithraState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())