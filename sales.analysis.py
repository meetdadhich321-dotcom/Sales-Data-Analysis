
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# 1. CREATE SALES DATA
# =====================================

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006,
                 1007, 1008, 1009, 1010, 1011, 1012],

    "Date": [
        "2025-01-05", "2025-01-08", "2025-01-12",
        "2025-01-15", "2025-02-03", "2025-02-10",
        "2025-02-18", "2025-02-25", "2025-03-04",
        "2025-03-12", "2025-03-20", "2025-03-28"
    ],

    "City": [
        "Kota", "Jaipur", "Kota", "Delhi",
        "Jaipur", "Kota", "Delhi", "Kota",
        "Jaipur", "Delhi", "Kota", "Jaipur"
    ],

    "Category": [
        "Electronics", "Accessories", "Electronics",
        "Accessories", "Electronics", "Accessories",
        "Electronics", "Electronics", "Accessories",
        "Electronics", "Accessories", "Electronics"
    ],

    "Product": [
        "Laptop", "Mouse", "Mobile", "Keyboard",
        "Laptop", "Mouse", "Mobile", "Laptop",
        "Keyboard", "Laptop", "Mouse", "Mobile"
    ],

    "Quantity": [1, 3, 2, 2, 1, 5, 3, 2, 4, 1, 6, 2],

    "Sales": [
        55000, 1200, 50000, 1800, 60000, 2000,
        72000, 110000, 3600, 58000, 2400, 48000
    ]
}

df = pd.DataFrame(data)

# Save CSV file automatically
df.to_csv("sales_data.csv", index=False)

print("Sales CSV file created successfully!")


# 2. DATA UNDERSTANDING


print("\nFirst 5 Records")
print(df.head())

print("\nDataset Information")
df.info()

print("\nDataset Shape")
print(df.shape)

print("\nStatistical Summary")
print(df.describe())

# 3. DATA CLEANING


print("\n--- Missing Values ---")
print(df.isnull().sum())

df = df.drop_duplicates()

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month_name()

df["Year"] = df["Date"].dt.year

print("\n--- Cleaned Data ---")
print(df.head())

# 4. KPI ANALYSIS

total_sales = df["Sales"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
average_order_value = total_sales / total_orders

print("\n--- SALES KPI ---")
print("Total Sales: ₹", total_sales)
print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)
print("Average Order Value: ₹", round(average_order_value, 2))

# 5. CITY-WISE SALES
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

print("\n--- City Wise Sales ---")
print(city_sales)


# 6. CATEGORY-WISE SALES
category_sales = df.groupby("Category")["Sales"].sum()

print("\n--- Category Wise Sales ---")
print(category_sales)

# 7. PRODUCT-WISE SALES


product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print("\n--- Product Wise Sales ---")
print(product_sales)

# 8. MONTH-WISE SALES


monthly_sales = df.groupby("Month")["Sales"].sum()

month_order = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]

monthly_sales = monthly_sales.reindex(month_order).dropna()

print("\n--- Monthly Sales ---")
print(monthly_sales)


# 9. TOP PERFORMANCE


print("\n--- Top Performance ---")
print("Top City:", city_sales.idxmax())
print("Top Product:", product_sales.idxmax())

# 10. CHARTS


plt.figure(figsize=(8, 5))
city_sales.plot(kind="bar", title="Sales by City")
plt.ylabel("Sales (₹)")
plt.tight_layout()
plt.savefig("city_sales.png")
plt.show()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar", title="Sales by Category")
plt.ylabel("Sales (₹)")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.show()

plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar", title="Sales by Product")
plt.ylabel("Sales (₹)")
plt.tight_layout()
plt.savefig("product_sales.png")
plt.show()

plt.figure(figsize=(8, 5))
monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend")
plt.ylabel("Sales (₹)")
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()


# 11. EXPORT REPORTS


city_sales.to_csv("city_sales_report.csv")
category_sales.to_csv("category_sales_report.csv")
product_sales.to_csv("product_sales_report.csv")
monthly_sales.to_csv("monthly_sales_report.csv")

df.to_csv("cleaned_sales_data.csv", index=False)


