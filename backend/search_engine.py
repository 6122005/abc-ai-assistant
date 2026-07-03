import re
from database import get_all_products


class ProductSearchEngine:
    def __init__(self):
        self.products = get_all_products()

    def extract_budget(self, text):
        """Extract budget from customer message."""

        text = text.lower()

        patterns = [
            r"under\s+(\d+)",
            r"below\s+(\d+)",
            r"less than\s+(\d+)",
            r"₹\s*(\d+)",
            r"(\d+)\s*rs"
        ]

        for pattern in patterns:
            match = re.search(pattern, text)
            if match:
                return int(match.group(1))

        return None

    def clean_query(self, text):
        """Remove unnecessary words."""

        stop_words = {
            "do", "you", "have", "is", "there",
            "any", "please", "show", "me",
            "want", "need", "looking", "for",
            "available", "can", "i", "buy",
            "tell", "about"
        }

        words = text.lower().split()

        return [word for word in words if word not in stop_words]

    def search(self, customer_message):
        """Search products using keyword matching and scoring."""

        budget = self.extract_budget(customer_message)
        keywords = self.clean_query(customer_message)

        results = []

        for product in self.products:

            searchable_text = (
                f"{product['name']} "
                f"{product['brand']} "
                f"{product['category']} "
                f"{product['description']}"
            ).lower()

            score = 0

            for keyword in keywords:
                if keyword in searchable_text:
                    score += 1

            if score > 0:

                if budget is not None:
                    if product["price"] <= budget:
                        results.append((score, product))
                else:
                    results.append((score, product))

        results.sort(key=lambda item: item[0], reverse=True)

        return [product for score, product in results]

    def similar_products(self, category):
        """Return products from the same category."""

        category = category.lower()

        similar = []

        for product in self.products:
            if product["category"].lower() == category:
                similar.append(product)

        return similar