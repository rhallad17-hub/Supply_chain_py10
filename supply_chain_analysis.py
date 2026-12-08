import pandas as pd

df = pd.read_csv(r"C:\Users\nagar\Downloads\chainDashforpy.csv")

print(df.head())

# Question 1: Total Orders
total_orders = len(df)
print("Total Orders:", total_orders)

# Question 2: Total Quantity Sold
total_quantity_sold = df["Number of products sold"].sum()
print("Total Quantity Sold:", total_quantity_sold)

# Question 3: What is the total revenue generated?

total_revenue = df["Revenue generated"].sum()

print("Total Revenue:", total_revenue)


# Question 4: Average Defect Rate

average_defect_rate = df["Defect rates"].mean()

print("Average Defect Rate:", average_defect_rate)


# Question 5: Total Shipping Cost

total_shipping_cost = df["Shipping costs"].sum()

print("Total Shipping Cost:", total_shipping_cost)

# Question 6: Total Manufacturing Cost

total_manufacturing_cost = df["Manufacturing costs"].sum()

print("Total Manufacturing Cost:", total_manufacturing_cost)

# Question 7: Revenue by Product Type like (skin care, haircare, cosmetics)

revenue_by_product = (
    df.groupby("Product type")["Revenue generated"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Product Type:")
print(revenue_by_product) 

# Question 8: Which location generates the highest revenue? (like mumbai, BLR, chennai, Delhi, kolkatta)

revenue_by_location = (
    df.groupby("Location")["Revenue generated"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Location:")
print(revenue_by_location)

