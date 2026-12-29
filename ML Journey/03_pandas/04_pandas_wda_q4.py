import numpy as np
import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106],
    "customer": ["Aarav", "Meera", "Aarav", "Rohan", "Meera", "Kabir"],
    "category": ["Electronics", "Books", "Books", "Electronics", "Home", "Books"],
    "qty": [1, 2, 1, 3, 1, None],
    "price": [450.0, 20.0, 25.0, 120.0, 80.0, 15.0],
    "order_date": [
        "2026-12-01", "2026-12-01", "2026-12-03",
        "2026-12-04", "2026-12-05", "2026-12-05",
    ],
})


q1 = orders.loc[
    (orders["category"] == "Electronics") & (orders["price"] >= 150),
    ["order_id", "price"]
]
print("--- Q1: Filtered Orders ---")
print(q1)


orders["qty"] = orders["qty"].fillna(1)
orders["total"] = orders["qty"] * orders["price"]
orders["final_price"] = np.where(
    orders["total"] >= 200,
    orders["total"] * 0.90,   
    orders["total"]
)
print("\n--- Q2: Math & Discount ---")
print(orders[["order_id", "qty", "price", "total", "final_price"]])


q3 = orders.groupby("customer").agg(
    total_orders=("order_id", "count"),
    total_spend=("total", "sum"),
    avg_price=("price", "mean"),
)
print("\n--- Q3: Customer Summary ---")
print(q3)


orders["order_date"] = pd.to_datetime(orders["order_date"])
q4 = (
    orders
    .sort_values(["order_date", "order_id"], ascending=False)
    .drop_duplicates(subset="customer", keep="first")
)
print("\n--- Q4: Latest Order Per Customer ---")
print(q4[["order_id", "customer", "order_date", "total"]])


q5 = pd.pivot_table(
    orders,
    index="category",
    columns="customer",
    values="total",
    aggfunc="sum",
    fill_value=0,
)
print("\n--- Q5: Pivot Table ---")
print(q5)