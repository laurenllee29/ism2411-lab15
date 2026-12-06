# Aggregate & Chart

# If someone who had never seen this dataset before looked at them for 10 seconds, they could definitely find the key finding. 
# Chart 1: South generated the highest total revenue at $596,255.96 which is above the average revenue by approximately 28.29%. 
# Chart 2: December had the highest monthly revenue at $112,847.60, which is 26.48% above the average monthly revenue.
# Chart 3: THe median order size is $144.0 while the mean order size $409.2
# The part that felt difficult was transferring the cleaned_sales.csv from lab 14 to lab 15. For some reason I had a really hard time with that. 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("data/cleaned_sales.csv")

df["order_date"] = pd.to_datetime(df["order_date"])

os.makedirs("charts", exist_ok=True)

#-- 1. Revenue by Region

revenue_by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(9, 5))

plt.bar(
    revenue_by_region["region"],
    revenue_by_region["revenue"],
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# The top region is South with $596255.96 

#--2. Monthly Revenue Trend

df["month"] = df["order_date"].dt.month

monthly_revenue = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
)

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o",
    linewidth=2
)

plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()

percentage_above_average = (
    (peak_revenue - average_revenue) / average_revenue * 100
)

print(f"Peak month: {peak_month}")
print(f"Percentage above average: {round(percentage_above_average, 2)}%")

# The peak month is December and the percentage above average is 26.48%

#--3. Order Size Distribution

plt.figure(figsize=(9, 5))

plt.hist(
    df["revenue"],
    bins=20,
    color="steelblue",
    edgecolor="white"
)

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

print(f"Median order size: ${round(median_order, 2)}")
print(f"Mean order size: ${round(mean_order, 2)}")

# It is right-skewed, for the business analyst this means to choose median

#--4. Custom Business Question

avg_order_by_category = (
    df.groupby("product_category")["revenue"].mean()
    .sort_values(ascending=True)
)

plt.figure(figsize=(10, 6))

plt.barh(
    avg_order_by_category.index,
    avg_order_by_category.values,
    color="darkcyan"
)

plt.title("Average Order Revenue by Product Category")
plt.xlabel("Average Order Revenue ($)")
plt.ylabel("Product Category")

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

#--5. Seaborn Version

plt.figure(figsize=(9, 5))

sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    hue="region",
    palette="viridis",
    legend=False
)

plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q5_seaborn_revenue.png")
plt.show()

# The biggest difference I noticed is how little code I had to write compared to the other parts. It also seemed more organized.

#--6. Multiple Aggregations

region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("order_id", "count")
    )
    .reset_index()
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\nRevenue and Order Count by Region:")
print(region_summary)

most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]

highest_aov = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]

print("\nRegion with Most Orders:")
print(most_orders["region"])

print("\nRegion with Highest Average Order Value:")
print(highest_aov["region"])

# The region that has the most orders is South with 1,439 orders. The region with the highest average order value is North with 452.253529. 


