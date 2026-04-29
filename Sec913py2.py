products = [
    {"name": "Laptop", "price": 1000},
    {"name": "Smartphone", "price": 500},   
    {"name": "Tablet", "price": 300},
    {"name": "Headphones", "price": 150}

]
min_price = int (input("Enter the minimum price: "))
max_price = int (input("Enter the maximum price: "))
filtered_products = [product for product in products if min_price <= product["price"] <= max_price]
sorted_products = sorted(filtered_products, key=lambda x: x["price"])
for product in sorted_products:
    print(product["name"], "-", product["price"])
    
    