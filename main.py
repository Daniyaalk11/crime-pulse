import pandas as pd
from sqlalchemy import create_engine, text

# Load dataset
df = pd.read_excel("data/Community-Safety-Data-2020-Q3-2026.xlsx", sheet_name="Community Crime")

# Initial data exploration
print(df.shape)
print(df.head())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.dtypes)

# Data validation
print("Invalid years:", (~df["Year"].between(2020, 2026)).sum())
print("Invalid months:", (~df["Month"].between(1, 12)).sum())
print("Negative crime counts:", (df["Total Crime"] < 0).sum())

# Validate quarter consistency
expected_quarter = (df["Month"] - 1) // 3 + 1
expected_quarter = "Qtr" + expected_quarter.astype(str)
print("Inconsistent quarters:", (df["Quarter"] != expected_quarter).sum())

# Validate month name consistency
month_mapping = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

mapped_months = df["Month_Name"].map(month_mapping)
print("Inconsistent months:", (mapped_months != df["Month"]).sum())

# Remove redundant columns
df = df.drop(columns = ["Quarter", "Month_Name"])
print(df.shape)

# Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)

# Explore categorical variables
print(df["category"].unique())
print(df["ward"].unique())
print(df["district"].unique())
print(df["community"].nunique())

# Examine categorical distributions
print(df["ward"].value_counts())
print(df["district"].value_counts())

# Connect to PostgreSQL
engine = create_engine("postgresql+psycopg:///crime_pulse")

# Test database connection
with engine.connect() as connection:
    result = connection.execute(text("SELECT 1"))
    print(result.scalar())


# Load data into PostgreSQL
df.to_sql(
    name="crime_data",
    con=engine,
    if_exists="fail",
    index=False
)

print("Data loaded into PostgreSQL.")