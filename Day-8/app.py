
import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log"),
        logging.StreamHandler()
    ]
)

from team import graph

print("MITHRA VASTRAS AI TEAM")
print("Enter a customer message or start with 'Owner:'")
print("Type 'quit' to exit.")

while True:

    msg = input("\nCustomer / Owner: ").strip()

    if msg.lower() == "quit":
        break

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4())
        },
        "recursion_limit": 15
    }

    try:

        result = graph.invoke(
            {
                "message": msg,
                "done": []
            },
            config
        )

        if "__interrupt__" in result:

            o = result["__interrupt__"][0].value["order"]

            print(
                f"\nOWNER APPROVAL REQUIRED\n"
                f"Customer: {o['name']}\n"
                f"Product: {o['item']}\n"
                f"Quantity: {o['qty']}\n"
                f"Colour: {o['colour']}\n"
                f"Date: {o['date']}\n"
                f"Total: Rs. {o['total']}"
            )

            answer = input("\nApprove? yes / no: ")

            result = graph.invoke(
                Command(resume=answer),
                config
            )

        print("\nBot:", result["reply"])

    except GraphRecursionError:

        print(
            "Bot: Sorry, that took longer than expected. "
            "The owner will respond personally."
        )

    except Exception:

        logging.getLogger("team").exception("error")

        print(
            "Bot: Sorry, something went wrong. Please try again."
        )
