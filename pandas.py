# ============================================================================
# PANDAS CHEAT SHEET - Programming and Systems Development Exam
# ============================================================================
# This cheat sheet covers all Pandas operations you'll need for your exam
# ============================================================================

import pandas as pd
import numpy as np

# ============================================================================
# 1. LOADING DATA
# ============================================================================

# --- Load CSV file (basic) ---
df = pd.read_csv('sales_data.csv')

# --- Load CSV with date parsing ---
df = pd.read_csv('sales_data.csv', parse_dates=['Date'])

# --- Load CSV with date parsing (dayfirst format) ---
df = pd.read_csv('sales_data.csv', parse_dates=['Date'], dayfirst=True)

# --- Load CSV with specific delimiter ---
df = pd.read_csv('data.csv', delimiter=';')

# --- Load CSV with specific encoding ---
df = pd.read_csv('data.csv', encoding='utf-8')


# ============================================================================
# 2. CREATING DATAFRAMES
# ============================================================================

# --- Create DataFrame from dictionary ---
data = {
    'Name': ['Amy', 'Ben', 'Ali'],
    'Height': [165, 172, 166]
}
df = pd.DataFrame(data)

# --- Create empty DataFrame with columns ---
df = pd.DataFrame(columns=['Name', 'Height'])

# --- Create DataFrame from lists ---
names = ['Amy', 'Ben', 'Ali']
heights = [165, 172, 166]
df = pd.DataFrame({'Name': names, 'Height': heights})


# ============================================================================
# 3. VIEWING DATA
# ============================================================================

# --- View first 5 rows ---
print(df.head())

# --- View first n rows ---
print(df.head(10))

# --- View last 5 rows ---
print(df.tail())

# --- View DataFrame info (columns, types, non-null counts) ---
print(df.info())

# --- View summary statistics ---
print(df.describe())

# --- View column names ---
print(df.columns)

# --- View data types ---
print(df.dtypes)

# --- View shape (rows, columns) ---
print(df.shape)

# --- View number of rows ---
print(len(df))


# ============================================================================
# 4. SELECTING DATA
# ============================================================================

# --- Select single column (returns Series) ---
names = df['Name']

# --- Select single column (returns DataFrame) ---
names = df[['Name']]

# --- Select multiple columns ---
subset = df[['Name', 'Height']]

# --- Select rows by index position (iloc) ---
first_row = df.iloc[0]
first_three = df.iloc[0:3]

# --- Select rows by label (loc) ---
row = df.loc[0]
rows = df.loc[0:2]

# --- Select specific cells ---
value = df.loc[0, 'Name']
value = df.iloc[0, 0]


# ============================================================================
# 5. FILTERING DATA
# ============================================================================

# --- Filter rows based on condition ---
tall_students = df[df['Height'] > 170]

# --- Filter with multiple conditions (AND) ---
result = df[(df['Height'] > 165) & (df['Height'] < 180)]

# --- Filter with multiple conditions (OR) ---
result = df[(df['Height'] < 165) | (df['Height'] > 180)]

# --- Filter using isin() ---
selected = df[df['Product'].isin(['Milk', 'Bread'])]

# --- Filter rows where column is NOT null ---
clean_df = df[df['Price'].notna()]

# --- Filter rows where column IS null ---
missing = df[df['Price'].isna()]


# ============================================================================
# 6. DATA CLEANING
# ============================================================================

# --- Check for missing values ---
print(df.isnull().sum())
print(df.isna().sum())

# --- Check if any missing values exist ---
print(df.isnull().any())

# --- Fill missing values with a specific value ---
df['Price'].fillna(0, inplace=True)

# --- Fill missing values with different values per column ---
df.fillna({
    'Product': 'Unknown',
    'Quantity': 0,
    'Price': 0.0,
    'Total': 0.0
}, inplace=True)

# --- Fill missing values with mean ---
df['Height'].fillna(df['Height'].mean(), inplace=True)

# --- Fill missing values with median ---
df['Height'].fillna(df['Height'].median(), inplace=True)

# --- Fill missing values with forward fill ---
df.fillna(method='ffill', inplace=True)

# --- Drop rows with missing values ---
df.dropna(inplace=True)

# --- Drop columns with missing values ---
df.dropna(axis=1, inplace=True)

# --- Drop duplicate rows ---
df.drop_duplicates(inplace=True)


# ============================================================================
# 7. DATE AND TIME OPERATIONS
# ============================================================================

# --- Convert column to datetime ---
df['Date'] = pd.to_datetime(df['Date'])

# --- Convert with specific format ---
df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y')

# --- Extract year, month, day ---
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day

# --- Extract month name ---
df['MonthName'] = df['Date'].dt.month_name()

# --- Convert to Period (Month) ---
df['Month_Period'] = df['Date'].dt.to_period('M')

# --- Convert datetime to string ---
df['Date_String'] = df['Date'].dt.strftime('%Y-%m-%d')
df['Date_String'] = df['Date'].dt.strftime('%d/%m/%Y')

# --- Filter by year ---
df_2023 = df[df['Date'].dt.year == 2023]

# --- Filter by date range ---
mask = (df['Date'] >= '2023-01-01') & (df['Date'] <= '2023-12-31')
df_2023 = df[mask]


# ============================================================================
# 8. ADDING AND MODIFYING COLUMNS
# ============================================================================

# --- Create new column from calculation ---
df['Total'] = df['Quantity'] * df['Price']

# --- Add new column with constant value ---
df['Store'] = 'Main Branch'

# --- Modify existing column ---
df['Height'] = df['Height'] / 100  # Convert cm to meters

# --- Create column based on condition ---
df['Category'] = df['Height'].apply(lambda x: 'Tall' if x > 175 else 'Short')

# --- Create column with multiple conditions ---
def categorize_height(height):
    if height < 165:
        return 'Short'
    elif height < 180:
        return 'Medium'
    else:
        return 'Tall'

df['Category'] = df['Height'].apply(categorize_height)

# --- Rename columns ---
df.rename(columns={'Height': 'Height_cm'}, inplace=True)


# ============================================================================
# 9. GROUPING AND AGGREGATION
# ============================================================================

# --- Group by single column and sum ---
product_sales = df.groupby('Product')['Quantity'].sum()

# --- Group by single column and multiple aggregations ---
summary = df.groupby('Product').agg({
    'Quantity': 'sum',
    'Price': 'mean',
    'Total': 'sum'
})

# --- Group by multiple columns ---
monthly_product = df.groupby(['Month', 'Product'])['Total'].sum()

# --- Group by and count ---
counts = df.groupby('Product').size()
counts = df.groupby('Product')['Quantity'].count()

# --- Group by with multiple statistics ---
stats = df.groupby('Product')['Price'].agg(['mean', 'min', 'max', 'count'])

# --- Reset index after groupby ---
result = df.groupby('Product')['Quantity'].sum().reset_index()


# ============================================================================
# 10. SORTING DATA
# ============================================================================

# --- Sort by single column (ascending) ---
df_sorted = df.sort_values('Height')

# --- Sort by single column (descending) ---
df_sorted = df.sort_values('Height', ascending=False)

# --- Sort by multiple columns ---
df_sorted = df.sort_values(['Product', 'Date'])

# --- Sort in place ---
df.sort_values('Height', ascending=False, inplace=True)


# ============================================================================
# 11. STATISTICS
# ============================================================================

# --- Calculate mean ---
mean_height = df['Height'].mean()

# --- Calculate median ---
median_height = df['Height'].median()

# --- Calculate minimum ---
min_height = df['Height'].min()

# --- Calculate maximum ---
max_height = df['Height'].max()

# --- Calculate standard deviation ---
std_height = df['Height'].std()

# --- Calculate sum ---
total_sales = df['Total'].sum()

# --- Count non-null values ---
count = df['Height'].count()

# --- Count total rows ---
total_rows = len(df)

# --- Get value counts ---
product_counts = df['Product'].value_counts()


# ============================================================================
# 12. SAVING DATA
# ============================================================================

# --- Save to CSV ---
df.to_csv('output.csv', index=False)

# --- Save to CSV with specific encoding ---
df.to_csv('output.csv', index=False, encoding='utf-8')

# --- Append to existing CSV ---
df.to_csv('output.csv', mode='a', header=False, index=False)


# ============================================================================
# 13. ITERATING OVER DATAFRAME
# ============================================================================

# --- Iterate over rows (returns Series) ---
for index, row in df.iterrows():
    print(row['Name'], row['Height'])

# --- Iterate over rows (returns tuple) ---
for row in df.itertuples():
    print(row.Name, row.Height)


# ============================================================================
# 14. APPLYING FUNCTIONS
# ============================================================================

# --- Apply function to column ---
df['Height_m'] = df['Height'].apply(lambda x: x / 100)

# --- Apply function to multiple columns ---
def calculate_total(row):
    return row['Quantity'] * row['Price']

df['Total'] = df.apply(calculate_total, axis=1)

# --- Map values ---
size_map = {'S': 'Small', 'M': 'Medium', 'L': 'Large'}
df['SizeName'] = df['Size'].map(size_map)


# ============================================================================
# 15. COMMON EXAM PATTERNS
# ============================================================================

# --- PATTERN 1: Load, clean, and calculate derived column ---
df = pd.read_csv('sales_data.csv', parse_dates=['Date'], dayfirst=True)
df.fillna({'Product': 'Unknown', 'Quantity': 0, 'Price': 0.0}, inplace=True)
df['Total'] = df['Quantity'] * df['Price']

# --- PATTERN 2: Extract date components for time-based analysis ---
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.to_period('M')

# --- PATTERN 3: Group and aggregate for summary statistics ---
monthly_sales = df.groupby('Month')['Total'].sum()
product_summary = df.groupby('Product')['Quantity'].sum()

# --- PATTERN 4: Calculate summary statistics ---
print(f"Total Records: {len(df)}")
print(f"Average: {df['Height'].mean():.2f}")
print(f"Minimum: {df['Height'].min()}")
print(f"Maximum: {df['Height'].max()}")

# --- PATTERN 5: Save results to text file ---
with open('summary.txt', 'w') as f:
    f.write(f"Total Records: {len(df)}\n")
    f.write(f"Average Height: {df['Height'].mean():.2f}\n")
    f.write(f"Min Height: {df['Height'].min()}\n")
    f.write(f"Max Height: {df['Height'].max()}\n")

# --- PATTERN 6: Check and correct data integrity ---
# Verify Total column matches Quantity * Price
df['Total_Calculated'] = df['Quantity'] * df['Price']
discrepancies = df[df['Total'] != df['Total_Calculated']]
if not discrepancies.empty:
    df['Total'] = df['Total_Calculated']
df.drop('Total_Calculated', axis=1, inplace=True)


# ============================================================================
# 16. QUICK REFERENCE - MOST COMMON OPERATIONS FOR YOUR EXAM
# ============================================================================

"""
LOADING:
    df = pd.read_csv('file.csv', parse_dates=['Date'], dayfirst=True)

CLEANING:
    df.fillna(0, inplace=True)
    df.fillna({'Col1': 0, 'Col2': 'Unknown'}, inplace=True)

DATE OPERATIONS:
    df['Date'] = pd.to_datetime(df['Date'])
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.to_period('M')

CALCULATIONS:
    df['Total'] = df['Quantity'] * df['Price']

STATISTICS:
    mean = df['Column'].mean()
    min_val = df['Column'].min()
    max_val = df['Column'].max()
    count = len(df)

GROUPING:
    grouped = df.groupby('Category')['Value'].sum()
    grouped = df.groupby('Month')['Total'].sum()

FILTERING:
    filtered = df[df['Year'] == 2023]
    filtered = df[df['Value'] > 100]

SORTING:
    sorted_df = df.sort_values('Column', ascending=False)

SAVING:
    df.to_csv('output.csv', index=False)
"""

print("Pandas Cheat Sheet Complete!")
