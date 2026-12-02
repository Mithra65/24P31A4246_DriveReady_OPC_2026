import csv, os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)

MENU = {
    "saree": 1450,
    "kurti": 899,
    "panche": 500
}

def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append one approved order to the orders file."""
    os.makedirs("data", exist_ok=True)
    is_new = not os.path.exists(path)

    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["name", "item", "qty", "date", "colour", "total"]
        )

        if is_new:
            writer.writeheader()

        writer.writerow(order)