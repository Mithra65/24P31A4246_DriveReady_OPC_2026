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



import chromadb
from langchain.tools import tool

# Mithra Vastras business information
FAQS = {
    "products": "Mithra Vastras offers sarees, kurtis and panche or dhotis.",
    "sarees": "Mithra Vastras offers different varieties of ethnic sarees.",
    "kurtis": "Mithra Vastras offers kurtis in different styles and sizes.",
    "panche": "Mithra Vastras also offers traditional panche and dhotis.",
    "price": "Product prices depend on the selected item. Check the current product price before answering.",
    "colours": "Customers can enquire about available colours for a product. Confirm availability before promising a colour.",
    "stock": "Product availability depends on current stock. The owner must confirm stock before an order is accepted.",
    "orders": "Customers can provide their name, product, quantity, colour and required date to place an order.",
    "confirmation": "An order is confirmed only after owner approval.",
    "payment": "Please contact the owner for payment details.",
    "delivery": "Please contact the owner to confirm delivery options.",
    "returns": "Please contact the owner for the return and exchange policy."
}

# Persistent ChromaDB storage
client = chromadb.PersistentClient(path="data/chroma")

faq = client.get_or_create_collection(
    name="mithra_vastras_faq"
)

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)


@tool
def get_price(item: str) -> str:
    """Get the price of a Mithra Vastras product."""
    item = item.lower().strip()

    if item in MENU:
        return f"The price of {item} is Rs. {MENU[item]}."

    return "Product price not found. Please ask the owner."


@tool
def is_open() -> str:
    """Check business operating hours."""
    return "Business operating hours are not configured. Please confirm with the owner."


@tool
def search_faq(question: str) -> str:
    """Search Mithra Vastras frequently asked questions."""
    result = faq.query(
        query_texts=[question],
        n_results=3
    )

    documents = result.get("documents", [[]])[0]

    if documents:
        return "\n".join(documents)

    return "I don't have that information. Please contact the owner."
