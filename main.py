import pandas as pd

# Function to clean any dataset
def clean_dataset(df):

    # Check if 'Salary' column exists
    # If yes, replace missing values with median
    if 'Salary' in df.columns:
        df['Salary'] = df['Salary'].fillna(df['Salary'].median())

    # Check if 'Performance Score' column exists (HR dataset)
    # Replace missing values with mean
    if 'Performance Score' in df.columns:
        df['Performance Score'] = df['Performance Score'].fillna(df['Performance Score'].mean())

    # Check if 'Product' column exists (E-commerce dataset)
    # Remove duplicate products
    if 'Product' in df.columns:
        df = df.drop_duplicates(subset=['Product'])

    # Check if 'Date' column exists
    if 'Date' in df.columns:
        # Convert Date column to proper datetime format
        # Invalid dates will become NaT (missing)
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

        # Remove rows where Date is missing or invalid
        df = df.dropna(subset=['Date'])

    # Return cleaned dataset
    return df

# 1. Company Dataset (tests missing Salary + invalid date)
company_data = {
    'Employee': ['arya', 'malala', 'harshitha', 'masha'],
    'Salary': [50000, None, 70000, None],
    'Date': ['2022-01-01', '2022-02-01', '2022-03-01', 'invalid']
}
company_df = pd.DataFrame(company_data)

# 2. E-commerce Dataset (tests duplicates + invalid date)
ecommerce_data = {
    'Product': ['Laptop', 'Mobile', 'Laptop', 'Tablet', 'Mobile'],
    'Price': [1000, 500, 1000, 300, 500],
    'Date': ['2022-01-01', '2022-02-01', 'wrong', '2022-04-01', '2022-05-01']
}
ecommerce_df = pd.DataFrame(ecommerce_data)

# 3. HR Dataset (tests missing performance score + invalid date)
hr_data = {
    'Employee': ['A', 'B', 'C', 'D'],
    'Performance Score': [80, None, 90, None],
    'Date': ['2022-01-01', 'bad', '2022-03-01', '2022-04-01']
}
hr_df = pd.DataFrame(hr_data)
print("Cleaned Company Dataset:")
print(clean_dataset(company_df))

print("\nCleaned E-commerce Dataset:")
print(clean_dataset(ecommerce_df))

print("\nCleaned HR Dataset:")
print(clean_dataset(hr_df))
