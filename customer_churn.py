import pandas as pd

# Read CSV file
df = pd.read_csv("customer_data.csv")

print("Customer Dataset")
print(df)

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

print("\nStatistics")
print(df.describe())

print("\nChurn Count")
print(df["Churn"].value_counts())

print("\nAverage Activity")
print(df.groupby("Churn")["Activity"].mean())

print("\nAverage Engagement")
print(df.groupby("Churn")["Engagement"].mean())

print("\nAverage Monthly Charges")
print(df.groupby("Churn")["MonthlyCharges"].mean())

print("\nCustomers Who Churned")
print(df[df["Churn"] == "Yes"])

print("\nRetention Suggestions")

for index, row in df.iterrows():
    if row["Churn"] == "Yes":
        print(f"Customer {row['CustomerID']} : Offer discounts and improve engagement.")