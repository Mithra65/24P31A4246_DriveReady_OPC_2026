
import logging
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import llm, MENU, get_price, is_open, search_faq, save_order

log = logging.getLogger("team")


class Order(BaseModel):
    name: str = Field(description="Customer's name")

    item: Literal["saree", "kurti", "panche"] = Field(
        description="Selected product"
    )

    qty: int = Field(description="Quantity", ge=1)

    date: str = Field(
        description="Required date as mentioned by customer"
    )

    colour: str = Field(description="Required product colour")


class OrderCheck(BaseModel):
    complete: bool = Field(
        description="True only when name, item, quantity, colour and date are given"
    )

    order: Optional[Order] = Field(
        default=None,
        description="Fill only when all order details are available"
    )


# SALES AND SUPPORT AGENT

SALES_PROMPT = """
You are the Sales and Customer Support Agent for Mithra Vastras,
an ethnic clothing business.

Products include sarees, kurtis and panche/dhotis.

Your responsibilities:
- Answer customer questions about products.
- Use get_price to check product prices.
- Use search_faq to answer common questions.
- Use is_open when asked about business operating hours.
- Collect customer name, product, quantity, colour and required date.
- Ask for missing order details.
- Calculate the total using the available product price.
- Tell the customer that the owner must approve the order.

Rules:
- For price questions, always call get_price before answering.
- Use only the exact price returned by get_price.
- Never guess or make up a product price.
"""


sales_agent = create_agent(
    model=llm,
    tools=[get_price, is_open, search_faq],
    system_prompt=SALES_PROMPT
)

checker = llm.with_structured_output(OrderCheck)

def is_order_request(message: str) -> bool:
    message = message.lower()

    order_keywords = [
        "i want",
        "i need",
        "i would like",
        "place an order",
        "book an order",
        "order a",
        "buy a",
        "purchase a",
        "i'd like to order"
    ]

    return any(keyword in message for keyword in order_keywords)


def sales(state: dict) -> dict:

    result = sales_agent.invoke({
        "messages": [
            {"role": "user", "content": state["message"]}
        ]
    })

    update = {
        "reply": result["messages"][-1].content,
        "done": state.get("done", []) + ["sales"]
    }

    # Extract order details only if the customer wants to place an order
    if is_order_request(state["message"]):

        try:
            check = checker.invoke(state["message"])

            if check.complete and check.order:

                o = check.order.model_dump()

                o["total"] = MENU[o["item"]] * o["qty"]

                update["order"] = o

        except Exception:
            log.exception("Could not extract order details")

    log.info("sales: order=%s", update.get("order"))

    return update

# MARKETING AGENT

MARKETING_PROMPT = """
You are the Marketing Agent for Mithra Vastras.

Mithra Vastras is an ethnic clothing business selling
sarees, kurtis and traditional panche/dhotis.

Your responsibilities:
- Write Instagram captions.
- Create product promotional content.
- Write attractive product descriptions.
- Create short business announcements.

Rules:
- Use a warm, attractive and professional tone.
- Keep social media posts short.
- Never invent product prices, discounts or offers.
- Never claim a product is available without confirmation.
- Only prepare drafts.
- Never publish anything automatically.
"""


def marketing(state: dict) -> dict:

    post = llm.invoke([
        ("system", MARKETING_PROMPT),
        ("human", state["message"])
    ]).content

    log.info("marketing: draft post written")

    return {
        "post": post,
        "reply": "Marketing draft for owner review:\n" + post,
        "done": state.get("done", []) + ["marketing"]
    }


# OWNER APPROVAL

def owner_approval(state: dict) -> dict:

    decision = interrupt({
        "question": "Approve this Mithra Vastras order?",
        "order": state["order"]
    })

    approved = str(decision).strip().lower() in ("yes", "y")

    log.info("owner_approval: approved=%s", approved)

    return {"approved": approved}


# OPERATIONS AGENT

def operations(state: dict) -> dict:

    o = state["order"]

    save_order(o)

    invoice = (
        f"INVOICE - MITHRA VASTRAS\n"
        f"Customer: {o['name']}\n"
        f"Product: {o['item']}\n"
        f"Quantity: {o['qty']}\n"
        f"Colour: {o['colour']}\n"
        f"Required Date: {o['date']}\n"
        f"Total: Rs. {o['total']}"
    )

    log.info("operations: saved and invoiced Rs %s", o["total"])

    return {
        "invoice": invoice,
        "reply": f"Your order has been confirmed!\n{invoice}",
        "done": state.get("done", []) + ["operations"]
    }


# DECLINE FUNCTION

def decline(state: dict) -> dict:

    log.info("decline: owner rejected order")

    return {
        "reply": "Sorry, we cannot confirm this order right now. Please contact Mithra Vastras for further assistance."
    }
