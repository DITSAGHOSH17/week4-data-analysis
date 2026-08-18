import pandas as pd

# Load the Excel dataset
df = pd.read_excel("Sample data (1).xlsx")

# Display the first 5 rows
print("First 5 rows:")
print(df.head())

# Display basic information
print("\nDataset Information:")
print(df.info())

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# -------------------------------
# DATA CLEANING
# -------------------------------

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Check column names after cleaning
print("\nCleaned Column Names:")
print(df.columns)

# Check missing values before handling them
print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing Discount Band values
df["Discount Band"] = df["Discount Band"].fillna("Unknown")

# Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Check duplicates again
print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

# -------------------------------
# EXPLORATORY DATA ANALYSIS (EDA)
# -------------------------------

# Basic statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Total Sales
total_sales = df["Sales"].sum()
print("\nTotal Sales:", total_sales)

# Total Profit
total_profit = df["Profit"].sum()
print("Total Profit:", total_profit)

# Total Units Sold
total_units = df["Units Sold"].sum()
print("Total Units Sold:", total_units)

# Total Discounts
total_discounts = df["Discounts"].sum()
print("Total Discounts:", total_discounts)

# Average Sales
average_sales = df["Sales"].mean()
print("Average Sales:", average_sales)

# Average Profit
average_profit = df["Profit"].mean()
print("Average Profit:", average_profit)

# Sales by Country
print("\nSales by Country:")
print(df.groupby("Country")["Sales"].sum().sort_values(ascending=False))

# Profit by Country
print("\nProfit by Country:")
print(df.groupby("Country")["Profit"].sum().sort_values(ascending=False))

# Sales by Product
print("\nSales by Product:")
print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False))

# Profit by Product
print("\nProfit by Product:")
print(df.groupby("Product")["Profit"].sum().sort_values(ascending=False))

# Sales by Segment
print("\nSales by Segment:")
print(df.groupby("Segment")["Sales"].sum().sort_values(ascending=False))

# Profit by Segment
print("\nProfit by Segment:")
print(df.groupby("Segment")["Profit"].sum().sort_values(ascending=False))

import matplotlib.pyplot as plt

# -------------------------------
# DATA VISUALIZATION
# -------------------------------

# 1. Sales by Country
sales_country = df.groupby("Country")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sales_country.plot(kind="bar")
plt.title("Total Sales by Country")
plt.xlabel("Country")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 2. Profit by Country
profit_country = df.groupby("Country")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
profit_country.plot(kind="bar")
plt.title("Total Profit by Country")
plt.xlabel("Country")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 3. Sales by Product
sales_product = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
sales_product.plot(kind="bar")
plt.title("Total Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 4. Profit by Segment
profit_segment = df.groupby("Segment")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
profit_segment.plot(kind="bar")
plt.title("Total Profit by Segment")
plt.xlabel("Segment")
plt.ylabel("Profit")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# 5. Sales Trend Over Time
sales_time = df.groupby("Date")["Sales"].sum()

plt.figure(figsize=(12, 6))
sales_time.plot(kind="line")
plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -----------------------------------
# STEP 2: Numerical Summary
# -----------------------------------

print("\n========== NUMERICAL SUMMARY ==========")

# Summary statistics for numerical columns
print("\nStatistical Summary:")
print(df.describe())

# Total Sales
print("\nTotal Sales:", df["Sales"].sum())

# Total Profit
print("Total Profit:", df["Profit"].sum())

# Average Sales
print("Average Sales:", df["Sales"].mean())

# Average Profit
print("Average Profit:", df["Profit"].mean())

# Minimum and Maximum Sales
print("Minimum Sales:", df["Sales"].min())
print("Maximum Sales:", df["Sales"].max())

# Minimum and Maximum Profit
print("Minimum Profit:", df["Profit"].min())
print("Maximum Profit:", df["Profit"].max())

# -----------------------------------
# STEP 3: Best Performing Country
# -----------------------------------

country_sales = df.groupby("Country")["Sales"].sum().sort_values(ascending=False)

print("\n========== SALES BY COUNTRY ==========")
print(country_sales)

print("\nBest Country by Sales:")
print(country_sales.idxmax())

print("Highest Sales:")
print(country_sales.max())

# -----------------------------------
# STEP 4: Best Performing Product
# -----------------------------------

product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print("\n========== SALES BY PRODUCT ==========")
print(product_sales)

print("\nBest Product by Sales:")
print(product_sales.idxmax())

print("Highest Product Sales:")
print(product_sales.max())


# -----------------------------------
# STEP 5: Best Performing Segment
# -----------------------------------

segment_sales = df.groupby("Segment")["Sales"].sum().sort_values(ascending=False)

print("\n========== SALES BY SEGMENT ==========")
print(segment_sales)

print("\nBest Segment by Sales:")
print(segment_sales.idxmax())

print("Highest Segment Sales:")
print(segment_sales.max())

# -----------------------------------
# STEP 6: Year-wise Sales and Profit
# -----------------------------------

yearly_sales = df.groupby("Year")["Sales"].sum()

yearly_profit = df.groupby("Year")["Profit"].sum()

print("\n========== YEAR-WISE SALES ==========")
print(yearly_sales)

print("\n========== YEAR-WISE PROFIT ==========")
print(yearly_profit)

print("\nBest Year by Sales:")
print(yearly_sales.idxmax())

print("Highest Yearly Sales:")
print(yearly_sales.max())

print("\nBest Year by Profit:")
print(yearly_profit.idxmax())

print("Highest Yearly Profit:")
print(yearly_profit.max())

# -----------------------------------
# STEP 7: Month-wise Sales
# -----------------------------------

monthly_sales = df.groupby("Month Number")["Sales"].sum()

print("\n========== MONTH-WISE SALES ==========")
print(monthly_sales)

print("\nBest Month by Sales:")
print(monthly_sales.idxmax())

print("Highest Monthly Sales:")
print(monthly_sales.max())

# -----------------------------------
# STEP 8: Month-wise Profit Analysis
# -----------------------------------

monthly_profit = df.groupby("Month Number")["Profit"].sum()

print("\n========== MONTH-WISE PROFIT ==========")
print(monthly_profit)

print("\nBest Month by Profit:")
print(monthly_profit.idxmax())

print("Highest Monthly Profit:")
print(monthly_profit.max())

print("\nWorst Month by Profit:")
print(monthly_profit.idxmin())

print("Lowest Monthly Profit:")
print(monthly_profit.min())

# -----------------------------------
# STEP 9: Overall Profit Margin
# -----------------------------------

profit_margin = (df["Profit"].sum() / df["Sales"].sum()) * 100

print("\n========== PROFIT MARGIN ==========")
print("Overall Profit Margin:", profit_margin, "%")

# -----------------------------------
# STEP 10: Discount Band Analysis
# -----------------------------------

discount_sales = df.groupby("Discount Band")["Sales"].sum().sort_values(ascending=False)

discount_profit = df.groupby("Discount Band")["Profit"].sum().sort_values(ascending=False)

print("\n========== SALES BY DISCOUNT BAND ==========")
print(discount_sales)

print("\n========== PROFIT BY DISCOUNT BAND ==========")
print(discount_profit)

print("\nBest Discount Band by Sales:")
print(discount_sales.idxmax())

print("Highest Sales:")
print(discount_sales.max())

print("\nBest Discount Band by Profit:")
print(discount_profit.idxmax())

print("Highest Profit:")
print(discount_profit.max())

# -----------------------------------
# STEP 11: Best Product by Profit
# -----------------------------------

product_profit = df.groupby("Product")["Profit"].sum().sort_values(ascending=False)

print("\n========== PROFIT BY PRODUCT ==========")
print(product_profit)

print("\nBest Product by Profit:")
print(product_profit.idxmax())

print("Highest Product Profit:")
print(product_profit.max())

# -----------------------------------
# STEP 12: Best Country by Profit
# -----------------------------------

country_profit = df.groupby("Country")["Profit"].sum().sort_values(ascending=False)

print("\n========== PROFIT BY COUNTRY ==========")
print(country_profit)

print("\nBest Country by Profit:")
print(country_profit.idxmax())

print("Highest Country Profit:")
print(country_profit.max())

# -----------------------------------
# STEP 13: Final EDA Insights
# -----------------------------------

print("\n========================================")
print("          FINAL EDA INSIGHTS")
print("========================================")

print("\n1. Total Sales:", df["Sales"].sum())
print("2. Total Profit:", df["Profit"].sum())
print("3. Overall Profit Margin:", profit_margin, "%")

print("\n4. Best Country by Sales:", country_sales.idxmax())
print("5. Best Country by Profit:", country_profit.idxmax())

print("\n6. Best Product by Sales:", product_sales.idxmax())
print("7. Best Product by Profit:", product_profit.idxmax())

print("\n8. Best Segment by Sales:", segment_sales.idxmax())
print("9. Best Year by Sales:", yearly_sales.idxmax())

print("\n10. Best Month by Sales:", monthly_sales.idxmax())
print("11. Best Month by Profit:", monthly_profit.idxmax())

print("\n12. Best Discount Band by Sales:", discount_sales.idxmax())
print("13. Best Discount Band by Profit:", discount_profit.idxmax())

# -----------------------------------
# STEP 14: Save Final Cleaned Dataset
# -----------------------------------

df.to_csv("final_cleaned_dataset.csv", index=False)

print("\n========================================")
print("Final cleaned dataset saved successfully!")
print("File: final_cleaned_dataset.csv")
print("========================================")

# -----------------------------------
# STEP 15: REGRESSION MODEL
# Predict Sales
# -----------------------------------

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

print("\n========================================")
print("          SALES REGRESSION MODEL")
print("========================================")

# Select features and target
X = df[[
    "Segment",
    "Country",
    "Product",
    "Discount Band",
    "Units Sold",
    "Profit",
    "Discounts",
    "Year",
    "Month Number"
]]

y = df["Sales"]

# Identify categorical and numerical columns
categorical_features = [
    "Segment",
    "Country",
    "Product",
    "Discount Band"
]

numerical_features = [
    "Units Sold",
    "Profit",
    "Discounts",
    "Year",
    "Month Number"
]

# Convert categorical columns into numerical form
preprocessor = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
        ("num", "passthrough", numerical_features)
    ]
)

# Create regression pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regressor", LinearRegression())
    ]
)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Predict sales
y_pred = model.predict(X_test)

# Calculate evaluation metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\nRegression Model Results:")
print("Mean Absolute Error (MAE):", mae)
print("Mean Squared Error (MSE):", mse)
print("Root Mean Squared Error (RMSE):", rmse)
print("R² Score:", r2)

# Display actual vs predicted sales
comparison = pd.DataFrame({
    "Actual Sales": y_test.values,
    "Predicted Sales": y_pred
})

print("\nActual vs Predicted Sales:")
print(comparison.head(10))

# -----------------------------------
# REGRESSION VISUALIZATION
# -----------------------------------

plt.figure(figsize=(8, 6))
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs Predicted Sales")
plt.tight_layout()
plt.show()

print("\n========================================")
print("Sales regression model completed!")
print("========================================")