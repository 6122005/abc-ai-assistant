from search_engine import ProductSearchEngine

from prompts import SYSTEM_PROMPT

from llm import ask_ai

from storage import save_chat


engine = ProductSearchEngine()


def format_products(products):

    if not products:

        return "No Products Found"

    text = ""

    for p in products:

        text += f"""
Product Name : {p['name']}
Brand : {p['brand']}
Category : {p['category']}
Price : ₹{p['price']}
Stock : {p['stock']}
Description : {p['description']}

"""

    return text


def generate_reply(customer_message):

    products = engine.search(customer_message)

    prompt = f"""
{SYSTEM_PROMPT}

Customer Question:

{customer_message}

Matching Products:

{format_products(products)}

Instructions:

1. If products exist,
answer using ONLY those products.

2. Mention

- Product
- Price
- Stock

3. If nothing matches,

politely say unavailable.

4. Recommend closest alternatives if possible.
"""

    reply = ask_ai(prompt)

    save_chat(
        customer_message,
        reply
    )

    return reply