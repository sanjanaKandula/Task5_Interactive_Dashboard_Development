import pandas as pd

# Load dataset
df = pd.read_csv("dashboard_data.csv")

print("===== INTERACTIVE DASHBOARD ANALYSIS =====")

# Dataset Information
print("\nDataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

# Handle Missing Values
for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].fillna(df[col].mode()[0])
    else:
        df[col] = df[col].fillna(df[col].median())

# Key Metrics
total_sales = df["Sales"].sum()
total_customers = df["Customers"].sum()
total_profit = df["Profit"].sum()

avg_sales = df["Sales"].mean()
avg_profit = df["Profit"].mean()

print("\n===== DASHBOARD METRICS =====")
print("Total Sales:", total_sales)
print("Total Customers:", total_customers)
print("Total Profit:", total_profit)
print("Average Sales:", round(avg_sales, 2))
print("Average Profit:", round(avg_profit, 2))

# Best Month
best_month = df.loc[df["Sales"].idxmax()]

print("\nBest Performing Month:")
print(best_month)

# Save Report
report = pd.DataFrame({
    "Total_Sales": [total_sales],
    "Total_Customers": [total_customers],
    "Total_Profit": [total_profit],
    "Average_Sales": [avg_sales],
    "Average_Profit": [avg_profit],
    "Best_Month": [best_month["Month"]]
})

report.to_csv("dashboard_report.csv", index=False)

print("\nDashboard Report Generated Successfully!")
print("Saved as dashboard_report.csv")