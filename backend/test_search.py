from search_engine import ProductSearchEngine

engine = ProductSearchEngine()

while True:

    query = input("\nCustomer Search: ")

    if query.lower() == "exit":
        break

    products = engine.search(query)

    print("\nMatched Products:\n")

    if not products:
        print("No products found.")

    else:
        for product in products:
            print(f"Name : {product['name']}")
            print(f"Brand : {product['brand']}")
            print(f"Price : ₹{product['price']}")
            print(f"Stock : {product['stock']}")
            print("-" * 40)