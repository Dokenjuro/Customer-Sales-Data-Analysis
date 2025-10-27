# analyze_sales_data.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# === Path to your cleaned dataset ===
data_path = r"C:\Users\HP\Documents\Granger_Analytics\Portfolio\Python_Data_Cleaning\sales_cleaned_fresh.csv"
df = pd.read_csv(data_path, parse_dates=["sale_date", "join_date"])

print(f"✅ Loaded {len(df):,} rows with {len(df.columns)} columns.")
print(df.head())

# === Basic checks ===
df.dropna(subset=["total_amount", "region"], inplace=True)
df["month"] = df["sale_date"].dt.to_period("M").astype(str)

# === 1. Core business metrics ===
total_revenue = df["total_amount"].sum()
total_customers = df["customer_id"].nunique()
total_orders = len(df)
avg_order_value = total_revenue / total_orders

print("\n--- BUSINESS KPIs ---")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Orders: {total_orders:,}")
print(f"Unique Customers: {total_customers:,}")
print(f"Average Order Value (AOV): ${avg_order_value:,.2f}")

# === 2. Monthly revenue trend ===
monthly_rev = df.groupby("month")["total_amount"].sum().reset_index()
plt.figure(figsize=(8,4))
sns.lineplot(data=monthly_rev, x="month", y="total_amount", marker="o")
plt.title("Monthly Revenue Trend")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(data_path), "monthly_revenue_trend.png"), dpi=200)
plt.close()

# === 3. Revenue by region ===
region_rev = df.groupby("region")["total_amount"].sum().reset_index().sort_values("total_amount", ascending=False)
plt.figure(figsize=(6,4))
sns.barplot(data=region_rev, x="region", y="total_amount", palette="viridis")
plt.title("Revenue by Region")
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(data_path), "revenue_by_region.png"), dpi=200)
plt.close()

# === 4. Top 10 customers ===
top_customers = df.groupby("name")["total_amount"].sum().reset_index().sort_values("total_amount", ascending=False).head(10)
plt.figure(figsize=(8,4))
sns.barplot(data=top_customers, y="name", x="total_amount", palette="magma")
plt.title("Top 10 Customers by Spending")
plt.xlabel("Total Revenue ($)")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(data_path), "top_customers.png"), dpi=200)
plt.close()

# === 5. Summary output ===
summary = {
    "Total Revenue ($)": round(total_revenue, 2),
    "Total Orders": total_orders,
    "Unique Customers": total_customers,
    "Average Order Value ($)": round(avg_order_value, 2),
    "Top Region": region_rev.iloc[0]["region"],
    "Top Customer": top_customers.iloc[0]["name"]
}

summary_df = pd.DataFrame([summary])
summary_csv = os.path.join(os.path.dirname(data_path), "summary_metrics.csv")
summary_df.to_csv(summary_csv, index=False)

print("\n✅ Analysis complete.")
print(f"Top region: {summary['Top Region']} | Top customer: {summary['Top Customer']}")
print(f"Visuals saved to: {os.path.dirname(data_path)}")
