# Author: Madie Baker
# ISM2411 Lab 15 - Aggregate & Chart

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Exercise 1 - Revenue by region

region = df.groupby("region")["revenue"].sum().reset_index()
region = region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=region, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

print("Top region:", region.iloc[0]["region"])
print("Top revenue:", region.iloc[0]["revenue"])
print("Average regional revenue:", region["revenue"].mean())

# Exercise 2 - Monthly revenue trend

df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum()
monthly = monthly.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(8, 5))
plt.plot(monthly.index, monthly.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak = monthly.idxmax()
average = monthly.mean()
percent = (monthly.max() - average) / average * 100

print("Peak month:", peak)
print("Peak revenue:", monthly.max())
print("Percentage above average:", round(percent, 2))

# Exercise 3 - Order size distribution

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="green", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())
print("Skewness:", df["revenue"].skew())

# Exercise 4 - Which region has the highest average order value?
# A bar chart makes it easy to compare regions.

average_order = df.groupby("region")["revenue"].mean()
average_order = average_order.sort_values(ascending=False)

plt.figure(figsize=(8, 5))
average_order.plot(kind="bar", color="orange")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Exercise 5 - Seaborn
# I used Seaborn for the first chart because it makes
# the chart look cleaner with less formatting code.

# Exercise 6 - Multiple aggregations

summary = df.groupby("region")["revenue"].agg(
    total_revenue="sum",
    order_count="count"
)

summary["average_order_value"] = (
    summary["total_revenue"] / summary["order_count"]
)

print(summary)
print("Most orders:", summary["order_count"].idxmax())
print("Highest average order value:",
      summary["average_order_value"].idxmax())

# Exercise 7
# Section comments are included before each chart.

print("All four charts have been saved.")
# Findings

# Q1: The South had the highest revenue at $605,454.95.

# Q2: December had the highest revenue at $199,684.11,
# which was 26.48% above the monthly average.

# Q3: The distribution is right-skewed. The median is
# $144.99 and the mean is $409.32. The median is better
# for understanding a typical order because large orders
# increase the mean.

# Q4: The North had the highest average order value
# at approximately $454.00.

# Exercise 6:
# The South had the most orders.
# The North had the highest average order value.

# Reflection

# 1. The charts have clear titles and labels that help
# readers understand the results quickly.

# 2. The South generated $605,454.95 in revenue,
# which was approximately 28.61% above the regional average.
# December generated $199,684.11, which was 26.48%
# above the monthly average.
# The median order was $144.99 compared to an average
# of $409.32, showing that large orders affect the average.

# 3. The hardest part was setting up the charts and
# getting Seaborn to work. Once everything was installed,
# the process became easier to understand.

# AI Disclosure: ChatGPT was used to assist with the code
# and understanding the results.