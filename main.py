print("===================================")
print(" RETAIL SALES ANALYSIS SYSTEM")
print("===================================")
print("Welcome to Retail Sales Analysis")

#SALES DATASET

sales = [
    {"product": "Laptop", "category": "Electronics", "quantity": 2, "price": 45000},
    {"product": "Mouse", "category": "Accessories", "quantity": 5, "price": 500},
    {"product": "Keyboard", "category": "Accessories", "quantity": 3, "price": 1200},
    {"product": "Mobile", "category": "Electronics", "quantity": 4, "price": 15000},
    {"product": "Headphones", "category": "Electronics", "quantity": 3, "price": 2000}
]
P
print("\nSALES RECORDS")

for item in sales:
    print(item)


 # CALCULATE TOTAL SALES REVENUE

total_revenue = 0

for item in sales:
    revenue = item["quantity"] * item["price"]
    total_revenue += revenue

print("\nTOTAL SALES REVENUE")
print("Total Revenue: Rs.", total_revenue) 

# CALCULATED TOTAL PRODUCT SOLD
total_quantity=0

for item in sales:
    total_quantity+=item["quantity"]

print("\nTOTAL PRODUCTS SOLD")
print("Total Quantity:", total_quantity)   

# FIND THE BEST-SELLING PRODUCT
best_selling_product=sales[0]

for item in sales:
    if item["quantity"] > best_selling_product["quantity"]:
        best_selling_product=item

print("\nBEST-SELLING PRODUCT")
print("Product:",best_selling_product["product"])
print("Quantity Sold:",best_selling_product["quantity"]) 

# FIND HIGHEST REVENUE PRODUCT

highest_revenue_product = sales[0]

for item in sales:
    revenue = item["quantity"] * item["price"]

    highest_revenue = highest_revenue_product["quantity"] * highest_revenue_product["price"]

    if revenue > highest_revenue:
        highest_revenue_product = item

print("\nHIGHEST REVENUE PRODUCT")
print("Product:", highest_revenue_product["product"])
print("Revenue:", highest_revenue_product["quantity"] * highest_revenue_product["price"])

# CATEGORY-WISE SALES ANALYSIS
category_sales={}

for item in sales:
    category=item["category"]
    revenue=item["quantity"] * item["price"]
    if category in category_sales:
        category_sales[category] += revenue
    else:
        category_sales[category]=revenue

print("\nCategory-wise Sales:")
print(category_sales)

print("\nHighest Revenue Category:")
print(max(category_sales,key=category_sales.get))

#CATEGORY-WISE SALES VISUALIZATION
import matplotlib.pyplot as plt

categories=list(category_sales.keys())
revenue= list(category_sales.values())

plt.bar(categories, revenue)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue")

plt.savefig("category_sales.png")
plt.show()
plt.close()

#PRODUCT-WISE REVENUE VISUALIZATION


product_revenue = {}

for item in sales:
    product = item["product"]
    revenue = item["quantity"] * item["price"]

    product_revenue[product] = product_revenue.get(product, 0) + revenue

fig, ax = plt.subplots(figsize=(8, 5))

ax.bar(product_revenue.keys(), product_revenue.values())

ax.set_title("Product-wise Revenue")
ax.set_xlabel("Products")
ax.set_ylabel("Revenue")

plt.xticks(rotation=45)
fig.tight_layout()
fig.savefig("product_revenue.png")
plt.show()

#SALES INSIGHTS AND BUSINESS RECOMMENDATIONS

total_revenue = sum(category_sales.values())

highest_category = max(category_sales, key=category_sales.get)

highest_product = max(product_revenue, key=product_revenue.get)

print("\n========== SALES INSIGHTS ==========")

print("Total Revenue:", total_revenue)

print("Best Performing Category:", highest_category)

print("Best Performing Product:", highest_product)

print("\n========== BUSINESS RECOMMENDATIONS ==========")

print("1. Focus more on high-performing product categories.")

print("2. Promote products with lower sales.")

print("3. Maintain sufficient stock of best-selling products.")

print("4. Use discounts and offers to increase sales.")

