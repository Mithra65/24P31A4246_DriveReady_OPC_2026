# DAY 2 – AI AGENTS

# Sweet Crumbs Home Bakery

# 1. Install OpenAI library
!pip install -q openai

# 2. Connect to Groq API

from google.colab import userdata
from openai import OpenAI, RateLimitError, APIConnectionError
import json
import functools

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

MODEL = "openai/gpt-oss-120b"

# Test API connection

response = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": "You are a funny joker"},
        {"role": "user", "content": "Tell me a joke"},
    ],
)

print(response.choices[0].message.content)


# 3. System prompt for Sweet Crumbs Bakery

SYSTEM = """ROLE: You are the assistant for Sweet Crumbs Home Bakery.
FACTS: We bake to order. Orders need 24 hours' notice.
All cakes have eggless versions.
Plum cake Rs 500. Chocolate cake Rs 650. Cupcake Rs 80.
RULES: Never promise a delivery time.
If the answer isn't in FACTS, say "I'll check with the owner."
FORMAT: Under 50 words, friendly, English or Telugu matching the customer."""

response = client.chat.completions.create(
    model=MODEL,
    temperature=0.2,
    messages=[
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": "Can I get an eggless cake today evening?"}
    ],
)

print(response.choices[0].message.content)
print(response.usage)


# 4. Menu dictionary

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

print(MENU)


# 5. Dictionary access
print(MENU.get("donut", "Donuts not available"))


# 6. Order dictionary

order = {
    "name": "Ravi",
    "item": "plum cake",
    "qty": 2,
    "eggless": True
}

print(order)


# 7. Calculate total price
print(order["qty"] * MENU[order["item"]])


# 8. Dictionary to JSON and JSON to dictionary

text = json.dumps(order)
back = json.loads(text)

print(text)

print(back)


# 9. Function to calculate price

def get_price(item: str, qty: int = 1) -> int:
    return MENU[item.lower().strip()] * qty

print(get_price("cupcake", 6))
print(get_price("Plum Cake"))


# 10. Function with docstring

def get_price(item, qty=1):
    """Return the total price in rupees for qty of an item on the Sweet Crumbs menu."""
    return MENU[item.lower().strip()] * qty

print(get_price("cupcake", 6))
print(get_price("Plum Cake"))


# 11. Decorator and logging

def log_call(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[log] {func.__name__}{args} -> {result!r}")
        return result

    return wrapper


@log_call
def get_price(item: str, qty: int = 1) -> int:
    """Return the total price in rupees for qty of an item on the menu."""
    return MENU[item.lower().strip()] * qty

get_price("cupcake", 6)


# 12. Chatbot with conversation history and memory
history = [
    {"role": "system", "content": SYSTEM}
]

MAX_TURNS = 8


def chat(user_text: str) -> str:

    history.append({"role": "user", "content": user_text})

    recent = [history[0]] + history[1:][-MAX_TURNS:]

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=recent,
            temperature=0.3
        )

        reply = response.choices[0].message.content

    except RateLimitError:
        reply = "We're a little busy. Please try again in a minute."

    except APIConnectionError:
        reply = "I can't reach the server right now. Please try again shortly."

    history.append({"role": "assistant", "content": reply})

    return reply


# PROMPT PARTS: WITHOUT RULES VS WITH RULES

# Without RULES

SYSTEM_WITHOUT_RULES = """ROLE: You are the assistant for Sweet Crumbs Home Bakery.

FACTS:
We bake to order. Orders need 24 hours' notice.
All cakes have eggless versions.
Plum cake Rs 500.
Chocolate cake Rs 650.
Cupcake Rs 80.

FORMAT:
Under 50 words, friendly, English or Telugu matching the customer.
"""

response = client.chat.completions.create(
    model=MODEL,
    temperature=0.2,
    messages=[
        {"role": "system", "content": SYSTEM_WITHOUT_RULES},
        {"role": "user", "content": "Can you deliver in 1 hour?"}
    ],
)

print(response.choices[0].message.content)


# With RULES

SYSTEM_WITH_RULES = """ROLE: You are the assistant for Sweet Crumbs Home Bakery.

FACTS:
We bake to order. Orders need 24 hours' notice.
All cakes have eggless versions.
Plum cake Rs 500.
Chocolate cake Rs 650.
Cupcake Rs 80.

RULES:
Never promise a delivery time.
If the answer isn't in FACTS, say "I'll check with the owner."

FORMAT:
Under 50 words, friendly, English or Telugu matching the customer.
"""

response = client.chat.completions.create(
    model=MODEL,
    temperature=0.2,
    messages=[
        {"role": "system", "content": SYSTEM_WITH_RULES},
        {"role": "user", "content": "Can you deliver in 1 hour?"}
    ],
)

print(response.choices[0].message.content)


# FEW-SHOT CLASSIFICATION
# 3 EXAMPLES AND 5 TEST MESSAGES

# Three examples

examples = [
    ("I want to buy a chocolate cake", "ORDER"),
    ("What is the price of a cupcake?", "ENQUIRY"),
    ("Thank you, have a nice day", "OTHER")
]


# Few-shot system prompt

CLASSIFIER_SYSTEM = """You are a customer message classifier for Sweet Crumbs Home Bakery.

Classify every customer message into one of these categories:

ORDER - Customer wants to purchase or place an order.
ENQUIRY - Customer asks about products, prices or availability.
OTHER - General greetings, thanks or unrelated messages.

Examples:

Message: I want to buy a chocolate cake
Category: ORDER

Message: What is the price of a cupcake?
Category: ENQUIRY

Message: Thank you, have a nice day
Category: OTHER

Return only the category name.
Do not provide explanations.
"""


# Five new test messages

test_messages = [
    "I need two plum cakes",
    "Do you have eggless cakes?",
    "Hello, how are you?",
    "I want to order 5 cupcakes",
    "How much does chocolate cake cost?"
]


for message in test_messages:

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": CLASSIFIER_SYSTEM},
            {"role": "user", "content": message}
        ]
    )

    category = response.choices[0].message.content.strip()

    print("\nMessage:", message)
    print("Category:", category)


# JSON OUTPUT AND json.loads() WITH TRY/EXCEPT

# System prompt for JSON order extraction

ORDER_SYSTEM = """You are an order assistant for Sweet Crumbs Home Bakery.

Extract the customer's order details.

Return ONLY valid JSON with these fields:

name
item
qty
date
eggless

Rules:
- name must be a string or null.
- item must be a string or null.
- qty must be an integer or null.
- date must be a string or null.
- eggless must be a boolean or null.
- If a value is not provided, use null.
- Do not include Markdown or explanations.
"""


# Ask chatbot to generate JSON

response = client.chat.completions.create(
    model=MODEL,
    temperature=0,
    messages=[
        {"role": "system", "content": ORDER_SYSTEM},
        {
            "role": "user",
            "content": "My name is Ravi. I want 2 eggless plum cakes on 5 December 2026."
        }
    ]
)

order_text = response.choices[0].message.content

print(order_text)


# Convert JSON string into Python dictionary

try:

    json_order = json.loads(order_text)

    print("\nJSON successfully converted!")
    print(json_order)

    print("\nORDER DETAILS:")
    print("Customer Name:", json_order["name"])
    print("Item:", json_order["item"])
    print("Quantity:", json_order["qty"])
    print("Date:", json_order["date"])
    print("Eggless:", json_order["eggless"])

except (json.JSONDecodeError, TypeError, KeyError) as e:

    print("Error while processing JSON:", e)



# MEMORY EXPERIMENT
# MAX_TURNS = 2

# Set memory limit to 2 messages

MAX_TURNS = 2

history = [
    {"role": "system", "content": SYSTEM}
]


# Chat function with limited memory

def memory_chat(user_text: str) -> str:

    history.append({
        "role": "user",
        "content": user_text
    })

    recent = [history[0]] + history[1:][-MAX_TURNS:]

    response = client.chat.completions.create(
        model=MODEL,
        messages=recent,
        temperature=0.3
    )

    reply = response.choices[0].message.content

    history.append({
        "role": "assistant",
        "content": reply
    })

    return reply


# First tell the chatbot your name

print("\nYou: My name is Mithra.")
print("Bot:", memory_chat("My name is Mithra."))


# Chat for three turns

print("\nYou: I like chocolate cake.")
print("Bot:", memory_chat("I like chocolate cake."))

print("\nYou: What is the price of plum cake?")
print("Bot:", memory_chat("What is the price of plum cake?"))

print("\nYou: Do you have cupcakes?")
print("Bot:", memory_chat("Do you have cupcakes?"))


# Ask the chatbot your name

print("\nYou: What is my name?")
print("Bot:", memory_chat("What is my name?"))


# REBUILD CHATBOT FOR YOUR OWN BUSINESS
# MITHRA VASTRAS

# 1. Create product catalogue

CATALOGUE = {
    "Bember Crush Saree": 1649,
    "Chennuri Saree": 1450,
    "Kalamkari Saree": 720,
    "Cotton Kurti Set": 899,
    "Roman Silk Kurti": 800
}

print("\nPRODUCT CATALOGUE:")
print(CATALOGUE)


# 2. Access catalogue items

print("\nPRODUCT PRICE:")
print(CATALOGUE["Bember Crush Saree"])

print("\nCHECK UNAVAILABLE PRODUCT:")
print(CATALOGUE.get("Silk Saree", "Product not available in catalogue"))


# 3. Function with docstring

def get_product_price(item, qty=1):
    """Return the total price in rupees for the selected Mithra Vastras product."""

    return CATALOGUE[item.strip()] * qty


print("\nPRICE CALCULATION:")
print(get_product_price("Bember Crush Saree"))
print(get_product_price("Cotton Kurti Set", 2))


# 4. Create custom SYSTEM prompt

MITHRA_SYSTEM = f"""ROLE:
You are a friendly customer assistant for Mithra Vastras,
an ethnic clothing business.

FACTS:
We sell sarees, kurtis and traditional ethnic wear.

PRODUCT CATALOGUE:
{json.dumps(CATALOGUE)}

RULES:
- Answer questions about products and prices using the catalogue.
- Do not invent product prices.
- Do not promise product availability without confirmation.
- For unavailable products or unknown information, say
  "Please contact Mithra Vastras for confirmation."
- Help customers with product enquiries and orders.

FORMAT:
Keep responses under 50 words.
Be polite and friendly.
Respond in English or Telugu matching the customer.
"""


# 5. Test the custom system prompt

response = client.chat.completions.create(
    model=MODEL,
    temperature=0.2,
    messages=[
        {"role": "system", "content": MITHRA_SYSTEM},
        {
            "role": "user",
            "content": "What is the price of Bember Crush Saree?"
        }
    ]
)

print("\nMITHRA VASTRAS CHATBOT TEST:")
print(response.choices[0].message.content)


# 6. Test different customer enquiries

business_messages = [
    "What is the price of Kalamkari Saree?",
    "Do you have cotton kurtis?",
    "I want to buy two Roman Silk Kurtis.",
    "What is the price of a Silk Saree?",
    "Hello, tell me about Mithra Vastras."
]


for message in business_messages:

    response = client.chat.completions.create(
        model=MODEL,
        temperature=0.2,
        messages=[
            {"role": "system", "content": MITHRA_SYSTEM},
            {"role": "user", "content": message}
        ]
    )

    print("\nCustomer:", message)
    print("Bot:", response.choices[0].message.content)

