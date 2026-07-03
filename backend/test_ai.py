# from database import *

# print("========== ALL PRODUCTS ==========\n")

# for product in get_all_products():
#     print(product)

# print("\n========== SEARCH ==========\n")

# print(search_products("Samsung"))

# print("\n========== CATEGORIES ==========\n")

# print(get_categories())

# print("\n========== LOW STOCK ==========\n")

# print(get_low_stock_products())

# print("\n========== TOTAL PRODUCTS ==========\n")

# print(get_total_products())

# print("\n========== TOTAL STOCK ==========\n")

# print(get_total_stock())

from core import generate_reply

print()

message = input("Customer : ")

print()

reply = generate_reply(message)

print("ABC AI :")

print()

print(reply)

# from search_engine import ProductSearchEngine

# engine = ProductSearchEngine()

# while True:
#     query = input("Search: ")

#     results = engine.search(query)

#     print("\nResults:\n")

#     for product in results:
#         print(product["name"], "-", product["price"])

#     print("-" * 40)