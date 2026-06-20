import pandas as pd
import random

categories = ["Electronics", "Fashion", "Home", "Beauty", "Sports"]

products = []

for i in range(1, 501):
    category = random.choice(categories)
    
    product = {
        "product_id": i,
        "product_name": f"Product{i}",
        "category": category,
        "price": random.randint(10, 2000),
        "quantity_sold": random.randint(1, 1000),
        "rating": round(random.uniform(3.0, 5.0), 1)
    }
    
    products.append(product)

df = pd.DataFrame(products)

df.to_csv("products_500.csv", index=False)

print("✅ 500 data generated successfully!")