import json
import os

BASE_DIR = os.path.dirname(__file__)
PRODUCT_FILE = os.path.join(BASE_DIR, "products.json")


def load_products():
    """Load all products from JSON."""
    with open(PRODUCT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def get_all_products():
    return load_products()


# def search_products(keyword):
#     """
#     Search by product name, brand or category.
#     """

#     keyword = keyword.lower()

#     products = load_products()

#     result = []

#     for product in products:

#         if (
#             keyword in product["name"].lower()
#             or keyword in product["brand"].lower()
#             or keyword in product["category"].lower()
#         ):
#             result.append(product)

#     return result

def search_products(keyword):
    """
    Search products using multiple words.

    Example:
        Samsung TV
        LG Machine
        Dell Laptop
    """

    products = load_products()

    words = keyword.lower().split()

    matched_products = []

    for product in products:

        searchable_text = (
            f"{product['name']} "
            f"{product['brand']} "
            f"{product['category']} "
            f"{product['description']}"
        ).lower()

        if all(word in searchable_text for word in words):
            matched_products.append(product)

    return matched_products


def get_dashboard_data():
    products = load_products()

    total_products = len(products)

    total_categories = len(
        set(
            product["category"]
            for product in products
        )
    )

    low_stock = len(
        [
            product
            for product in products
            if product["stock"] <= 3
        ]
    )

    total_stock = sum(
        product["stock"]
        for product in products
    )

    return {
        "total_products": total_products,
        "total_categories": total_categories,
        "low_stock": low_stock,
        "total_stock": total_stock,
    }

def get_product_by_id(product_id):

    products = load_products()

    for product in products:

        if product["id"] == product_id:
            return product

    return None


def get_categories():

    products = load_products()

    categories = set()

    for product in products:
        categories.add(product["category"])

    return sorted(list(categories))


def get_low_stock_products(limit=3):

    products = load_products()

    return [p for p in products if p["stock"] <= limit]


def get_total_products():

    return len(load_products())


def get_total_stock():

    products = load_products()

    return sum(product["stock"] for product in products)