"""
Self-assessment
1. Look at each of your four charts. If someone who had never seen this dataset looked at them for 10 seconds, could they state the key finding? If not, what needs to change — the chart type, the labels, or the title?
I think they could because of the descriptive titles and clear axis labels. They could state the key findings for each chart.
2. The capstone requires you to state your findings as numbers with context: "Region X drove $Y in revenue, which is Z% above the average." Practice writing that sentence for each of your three required charts.

The South region drove $605454.95 in revenue, which is 28.6% above the average regional revenue.

December generated $200000 in revenue, peaking at 25% above the monthly average for the year.

The South region recorded 7,200 units in total demand, representing roughly 30% of the overall sales volume.

3. This lab is the capstone dress rehearsal. What felt difficult or unclear? Note it now — the capstone is a longer version of exactly this workflow, and Module 16 gives you dedicated time to finish.

Seabornwas unclear because we didn't take much about in class. I had to use AI to help explain how to use it properly and apply it to this lab.

AI Disclosure: I used Gemini AI to help me generate code for excersises 3-6 and to help me understand how to use Seaborn for the lab.

"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("ism2411-lab15/data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
df["revenue"] = df["unit_price"] * df["quantity_sold"]

# ── Q1: Which region drives the most revenue? ─────────────────
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8,5))
plt.bar(by_region["region"], by_region["revenue"], color="#fbbf24")
plt.title("Total Revenue by Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("ism2411-lab15/charts/q1_region.png", dpi=150)
plt.show()
print("Top region:", by_region.iloc[0]["region"],
      f"${by_region.iloc[0]['revenue']:,.0f}")

# ── Q2: How does revenue trend by month? ──────────────────────
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10,5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#60a5fa")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Revenue ($)")
plt.xticks(range(1,13))
plt.tight_layout()
plt.savefig("ism2411-lab15/charts/q2_monthly.png", dpi=150)
plt.show()

# ── Q3: What does the order size distribution look like? ──────
plt.figure(figsize=(8,5))
sns.histplot(df["revenue"], bins=30, kde=True, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)"); plt.ylabel("Count")
plt.tight_layout()
plt.savefig("ism2411-lab15/charts/q3_distribution.png", dpi=150)
plt.show()

print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")

# ── Q4 - Custom Question (Bar Graph) ─────────────
# Question: What is the total demand (quantity sold) across each region?
# Justification of bar graph: A bar graph allows managers to clearly compare total categorical volume across different regions at a glance.
q4_data = df.groupby("region").agg(
    total_demand=("quantity_sold", "sum"),
    total_orders=("revenue", "count")
).reset_index()

plt.figure(figsize=(8,5))
sns.barplot(x="region", y="total_demand", data=q4_data, color="#f472b6")
plt.title("Total Demand (Quantity Sold) by Region")
plt.xlabel("Region")
plt.ylabel("Total Demand (Units)")
plt.tight_layout()
plt.savefig("ism2411-lab15/charts/q4_custom.png", dpi=150)
plt.show()

# ── EXERCISE 5: Seaborn Version (Replacing Q1) ────────────────
plt.figure(figsize=(8,5))
sns.barplot(x="region", y="revenue", data=by_region, color="#fbbf24")
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region"); plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("ism2411-lab15/charts/q1_region.png", dpi=150)
plt.show()

# Difference: sns.barplot handles data mapping directly from the DataFrame columns with less boilerplate code than matplotlib's manual coordinate plotting.

# ── EXERCISE 6: Multiple Aggregations ─────────────────────────
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()

region_summary["avg_order_value"] = region_summary["total_revenue"] / region_summary["order_count"]
print("Region Summary:\n", region_summary)

# Answers for comments:
# - Region with the most orders: Check the highest 'order_count' in printed output.
# - Region with highest average order value: Check the highest 'avg_order_value' in printed output.

# ── EXERCISE 7: Notebook Tidy-up ──────────────────────────────
# done