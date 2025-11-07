"""
COMPREHENSIVE PYTHON EXAM CHEATSHEET
Programming and Systems Development - Final Lab Exam
All concepts with multiple use cases
"""

import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np

# ============================================================================
# SECTION 1: PANDAS - DATA LOADING AND MANIPULATION
# ============================================================================

print("=" * 80)
print("SECTION 1: PANDAS DATA MANIPULATION")
print("=" * 80)

# --- 1.1 LOADING DATA ---
print("\n1.1 LOADING DATA")

# Basic CSV loading
df = pd.read_csv('sales_data.csv')

# Loading with date parsing (multiple date formats)
df_dates = pd.read_csv('sales_data.csv', parse_dates=['Date'], dayfirst=True)
# dayfirst=True for DD/MM/YYYY format
# For MM/DD/YYYY format, use dayfirst=False (default)

# Loading with custom settings
df_custom = pd.read_csv('sales_data.csv', 
                        parse_dates=['Date'],
                        dayfirst=True,
                        encoding='utf-8',
                        delimiter=',')

print(f"Data loaded: {len(df)} rows")
print(df.head(3))

# --- 1.2 DATA INSPECTION ---
print("\n1.2 DATA INSPECTION")

print(f"Shape: {df.shape}")  # (rows, columns)
print(f"Columns: {df.columns.tolist()}")
print(f"Data types:\n{df.dtypes}")
print(f"\nInfo:")
df.info()
print(f"\nStatistics:\n{df.describe()}")

# Check for missing values
print(f"\nMissing values:\n{df.isnull().sum()}")
print(f"Total missing: {df.isnull().sum().sum()}")

# --- 1.3 DATA CLEANING ---
print("\n1.3 DATA CLEANING")

# Method 1: Fill with specific values
df_filled = df.fillna({
    'Product': 'Unknown',
    'Quantity': 0,
    'Price': 0.0,
    'Total': 0.0
})

# Method 2: Fill with mean/median
df['Price'].fillna(df['Price'].mean(), inplace=True)
df['Quantity'].fillna(df['Quantity'].median(), inplace=True)

# Method 3: Forward fill (copy previous value)
df['Product'].fillna(method='ffill', inplace=True)

# Method 4: Backward fill (copy next value)
df['Product'].fillna(method='bfill', inplace=True)

# Method 5: Drop rows with missing values
df_dropped = df.dropna()

# Drop rows where specific column is missing
df_dropped_product = df.dropna(subset=['Product'])

# --- 1.4 DATE MANIPULATION ---
print("\n1.4 DATE MANIPULATION")

# Convert to datetime
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# Extract date components
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day'] = df['Date'].dt.day
df['DayOfWeek'] = df['Date'].dt.dayofweek  # Monday=0, Sunday=6
df['DayName'] = df['Date'].dt.day_name()
df['MonthName'] = df['Date'].dt.month_name()

# Create Period for grouping
df['MonthPeriod'] = df['Date'].dt.to_period('M')  # Monthly period
df['QuarterPeriod'] = df['Date'].dt.to_period('Q')  # Quarterly period

# Date filtering
df_2023 = df[df['Date'].dt.year == 2023]
df_jan_2023 = df[(df['Date'].dt.year == 2023) & (df['Date'].dt.month == 1)]

# Date range filtering
start_date = pd.to_datetime('2023-01-01')
end_date = pd.to_datetime('2023-12-31')
df_range = df[(df['Date'] >= start_date) & (df['Date'] <= end_date)]

print("Date components added")
print(df[['Date', 'Year', 'Month', 'DayName']].head(3))

# --- 1.5 DATA VALIDATION AND CORRECTION ---
print("\n1.5 DATA VALIDATION")

# Ensure Total = Quantity * Price
df['Calculated_Total'] = df['Quantity'] * df['Price']
df['Total_Correct'] = df['Total'] == df['Calculated_Total']

# Correct discrepancies
df['Total'] = df['Quantity'] * df['Price']

# Remove duplicates
df_no_duplicates = df.drop_duplicates()
df_no_duplicates = df.drop_duplicates(subset=['Date', 'Product'])

print(f"Duplicates removed: {len(df) - len(df_no_duplicates)}")

# --- 1.6 GROUPING AND AGGREGATION ---
print("\n1.6 GROUPING AND AGGREGATION")

# Simple groupby
product_totals = df.groupby('Product')['Quantity'].sum()
print("\nTotal quantity by product:")
print(product_totals)

# Multiple aggregations
product_stats = df.groupby('Product').agg({
    'Quantity': ['sum', 'mean', 'count'],
    'Price': ['mean', 'min', 'max'],
    'Total': 'sum'
})
print("\nProduct statistics:")
print(product_stats)

# Group by multiple columns
monthly_product = df.groupby(['MonthPeriod', 'Product'])['Total'].sum()
print("\nMonthly sales by product:")
print(monthly_product.head())

# Group by date period
monthly_sales = df.groupby('MonthPeriod')['Total'].sum()
print("\nMonthly total sales:")
print(monthly_sales)

# --- 1.7 SORTING ---
print("\n1.7 SORTING")

# Sort by one column
df_sorted = df.sort_values('Total', ascending=False)

# Sort by multiple columns
df_sorted_multi = df.sort_values(['Date', 'Product'], ascending=[True, False])

# Sort index
df_sorted_index = df.sort_index()

print("Sorted data (top 3 by Total):")
print(df_sorted[['Date', 'Product', 'Total']].head(3))

# --- 1.8 FILTERING ---
print("\n1.8 FILTERING")

# Simple filter
high_sales = df[df['Total'] > 100]

# Multiple conditions (AND)
filtered = df[(df['Product'] == 'Chocolate') & (df['Quantity'] > 3)]

# Multiple conditions (OR)
filtered_or = df[(df['Product'] == 'Chocolate') | (df['Product'] == 'Biscuits')]

# Using isin for multiple values
selected_products = df[df['Product'].isin(['Chocolate', 'Biscuits', 'Sweets'])]

# String operations
contains_juice = df[df['Product'].str.contains('Juice', na=False)]

print(f"High sales records: {len(high_sales)}")

# ============================================================================
# SECTION 2: MATPLOTLIB - DATA VISUALIZATION
# ============================================================================

print("\n" + "=" * 80)
print("SECTION 2: MATPLOTLIB VISUALIZATION")
print("=" * 80)

# --- 2.1 BAR CHARTS ---
print("\n2.1 BAR CHARTS")

# Simple bar chart
product_sales = df.groupby('Product')['Quantity'].sum()
plt.figure(figsize=(10, 6))
product_sales.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Product Sales Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Product', fontsize=12)
plt.ylabel('Total Quantity Sold', fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('bar_chart.png', dpi=300, bbox_inches='tight')
plt.close()

# Horizontal bar chart
product_sales.plot(kind='barh', color='lightcoral')
plt.title('Product Sales (Horizontal)')
plt.xlabel('Quantity')
plt.tight_layout()
plt.close()

# Grouped bar chart
monthly_product_sales = df.groupby(['MonthPeriod', 'Product'])['Quantity'].sum().unstack()
monthly_product_sales.plot(kind='bar', figsize=(12, 6))
plt.title('Monthly Sales by Product')
plt.ylabel('Quantity')
plt.legend(title='Product', bbox_to_anchor=(1.05, 1))
plt.tight_layout()
plt.close()

print("Bar charts created")

# --- 2.2 LINE PLOTS ---
print("\n2.2 LINE PLOTS")

# Simple line plot
monthly_sales = df.groupby('MonthPeriod')['Total'].sum()
plt.figure(figsize=(12, 6))
monthly_sales.plot(kind='line', marker='o', linewidth=2, markersize=8, color='green')
plt.title('Total Sales Over Time', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Total Sales', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('line_plot.png', dpi=300, bbox_inches='tight')
plt.close()

# Multiple lines
product_monthly = df.groupby(['MonthPeriod', 'Product'])['Total'].sum().unstack()
plt.figure(figsize=(12, 6))
for column in product_monthly.columns:
    plt.plot(product_monthly.index.astype(str), product_monthly[column], 
             marker='o', label=column, linewidth=2)
plt.title('Sales Trend by Product')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.close()

print("Line plots created")

# --- 2.3 SCATTER PLOTS ---
print("\n2.3 SCATTER PLOTS")

plt.figure(figsize=(10, 6))
plt.scatter(df['Quantity'], df['Total'], alpha=0.5, c=df['Price'], cmap='viridis')
plt.colorbar(label='Price')
plt.title('Quantity vs Total Sales')
plt.xlabel('Quantity')
plt.ylabel('Total')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.close()

print("Scatter plot created")

# --- 2.4 PIE CHARTS ---
print("\n2.4 PIE CHARTS")

product_distribution = df.groupby('Product')['Total'].sum()
plt.figure(figsize=(10, 8))
plt.pie(product_distribution, labels=product_distribution.index, autopct='%1.1f%%',
        startangle=90, colors=plt.cm.Pastel1.colors)
plt.title('Sales Distribution by Product')
plt.axis('equal')
plt.tight_layout()
plt.close()

print("Pie chart created")

# --- 2.5 HISTOGRAMS ---
print("\n2.5 HISTOGRAMS")

plt.figure(figsize=(10, 6))
plt.hist(df['Total'], bins=20, edgecolor='black', color='orange', alpha=0.7)
plt.title('Distribution of Total Sales')
plt.xlabel('Total Sales')
plt.ylabel('Frequency')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.close()

print("Histogram created")

# --- 2.6 SUBPLOTS ---
print("\n2.6 SUBPLOTS")

fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Plot 1: Bar chart
product_sales.plot(kind='bar', ax=axes[0, 0], color='skyblue')
axes[0, 0].set_title('Product Sales')
axes[0, 0].set_ylabel('Quantity')

# Plot 2: Line plot
monthly_sales.plot(kind='line', ax=axes[0, 1], marker='o', color='green')
axes[0, 1].set_title('Monthly Sales Trend')
axes[0, 1].set_ylabel('Total Sales')

# Plot 3: Pie chart
axes[1, 0].pie(product_distribution, labels=product_distribution.index, autopct='%1.1f%%')
axes[1, 0].set_title('Sales Distribution')

# Plot 4: Histogram
axes[1, 1].hist(df['Total'], bins=15, edgecolor='black', color='coral')
axes[1, 1].set_title('Sales Distribution')
axes[1, 1].set_xlabel('Total')
axes[1, 1].set_ylabel('Frequency')

plt.tight_layout()
plt.savefig('subplots.png', dpi=300, bbox_inches='tight')
plt.close()

print("Subplots created")

# ============================================================================
# SECTION 3: SQLITE DATABASE OPERATIONS
# ============================================================================

print("\n" + "=" * 80)
print("SECTION 3: SQLITE DATABASE OPERATIONS")
print("=" * 80)

# --- 3.1 DATABASE CONNECTION ---
print("\n3.1 DATABASE CONNECTION")

# Create/connect to database
conn = sqlite3.connect('SalesDB.db')
cursor = conn.cursor()

print("Database connected")

# --- 3.2 TABLE CREATION ---
print("\n3.2 TABLE CREATION")

# Create table with different data types
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Date TEXT NOT NULL,
        Product TEXT NOT NULL,
        Quantity INTEGER,
        Price REAL,
        Total REAL,
        UNIQUE(Date, Product)
    )
''')

# Create another table with foreign key
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT UNIQUE NOT NULL,
        category TEXT,
        stock_level INTEGER DEFAULT 0
    )
''')

# Create table with constraints
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        created_date TEXT DEFAULT CURRENT_TIMESTAMP,
        CHECK (length(name) >= 3)
    )
''')

conn.commit()
print("Tables created")

# --- 3.3 DATA INSERTION ---
print("\n3.3 DATA INSERTION")

# Convert date to string for database
df['Date_str'] = df['Date'].dt.strftime('%Y-%m-%d')

# Method 1: Insert with executemany (faster for bulk)
data_to_insert = df[['Date_str', 'Product', 'Quantity', 'Price', 'Total']].values.tolist()
cursor.executemany('''
    INSERT OR IGNORE INTO Sales (Date, Product, Quantity, Price, Total)
    VALUES (?, ?, ?, ?, ?)
''', data_to_insert)

# Method 2: Insert one by one
for _, row in df.head(5).iterrows():
    cursor.execute('''
        INSERT OR IGNORE INTO Sales (Date, Product, Quantity, Price, Total)
        VALUES (?, ?, ?, ?, ?)
    ''', (row['Date_str'], row['Product'], row['Quantity'], row['Price'], row['Total']))

# Method 3: Insert or Replace
cursor.execute('''
    INSERT OR REPLACE INTO Sales (Date, Product, Quantity, Price, Total)
    VALUES (?, ?, ?, ?, ?)
''', ('2023-01-01', 'Test Product', 10, 5.0, 50.0))

conn.commit()
print(f"Data inserted: {cursor.rowcount} rows")

# --- 3.4 QUERYING DATA ---
print("\n3.4 QUERYING DATA")

# Simple SELECT
cursor.execute('SELECT * FROM Sales LIMIT 5')
results = cursor.fetchall()
print("\nFirst 5 rows:")
for row in results:
    print(row)

# SELECT with WHERE clause
cursor.execute('''
    SELECT Product, SUM(Total) as TotalSales
    FROM Sales
    WHERE strftime('%Y', Date) = '2023'
    GROUP BY Product
''')
print("\nProduct totals for 2023:")
for row in cursor.fetchall():
    print(f"Product: {row[0]}, Total: {row[1]}")

# Complex query with multiple conditions
cursor.execute('''
    SELECT 
        Product,
        COUNT(*) as TransactionCount,
        SUM(Quantity) as TotalQuantity,
        AVG(Price) as AvgPrice,
        MIN(Total) as MinSale,
        MAX(Total) as MaxSale,
        SUM(Total) as TotalSales
    FROM Sales
    WHERE strftime('%Y', Date) = '2023'
    GROUP BY Product
    HAVING SUM(Total) > 500
    ORDER BY TotalSales DESC
''')
print("\nDetailed product analysis:")
for row in cursor.fetchall():
    print(row)

# --- 3.5 AGGREGATE FUNCTIONS ---
print("\n3.5 AGGREGATE FUNCTIONS")

# SUM
cursor.execute("SELECT SUM(Total) FROM Sales WHERE strftime('%Y', Date) = '2023'")
total_sales = cursor.fetchone()[0]
print(f"\nTotal sales 2023: {total_sales}")

# COUNT
cursor.execute("SELECT COUNT(*) FROM Sales")
row_count = cursor.fetchone()[0]
print(f"Total records: {row_count}")

# AVG
cursor.execute("SELECT AVG(Total) FROM Sales")
avg_sale = cursor.fetchone()[0]
print(f"Average sale: {avg_sale}")

# MIN and MAX
cursor.execute("SELECT MIN(Total), MAX(Total) FROM Sales")
min_sale, max_sale = cursor.fetchone()
print(f"Min sale: {min_sale}, Max sale: {max_sale}")

# --- 3.6 DATE FILTERING ---
print("\n3.6 DATE FILTERING")

# Filter by year
cursor.execute('''
    SELECT * FROM Sales 
    WHERE strftime('%Y', Date) = '2023'
    LIMIT 5
''')
print("\n2023 records:")
print(cursor.fetchall()[:3])

# Filter by month
cursor.execute('''
    SELECT * FROM Sales 
    WHERE strftime('%Y-%m', Date) = '2023-01'
    LIMIT 3
''')
print("\nJanuary 2023 records:")
print(cursor.fetchall())

# Filter by date range
cursor.execute('''
    SELECT * FROM Sales 
    WHERE Date BETWEEN '2023-01-01' AND '2023-03-31'
    LIMIT 3
''')
print("\nQ1 2023 records:")
print(cursor.fetchall())

# --- 3.7 JOINS ---
print("\n3.7 JOINS")

# Insert sample products
cursor.execute("INSERT OR IGNORE INTO Products (product_name, category) VALUES ('Chocolate', 'Confectionery')")
cursor.execute("INSERT OR IGNORE INTO Products (product_name, category) VALUES ('Biscuits', 'Bakery')")
conn.commit()

# INNER JOIN
cursor.execute('''
    SELECT s.Product, p.category, SUM(s.Total) as TotalSales
    FROM Sales s
    INNER JOIN Products p ON s.Product = p.product_name
    GROUP BY s.Product, p.category
''')
print("\nJoined data:")
for row in cursor.fetchall():
    print(row)

# --- 3.8 UPDATE AND DELETE ---
print("\n3.8 UPDATE AND DELETE")

# UPDATE
cursor.execute('''
    UPDATE Sales 
    SET Total = Quantity * Price
    WHERE Total != Quantity * Price
''')
conn.commit()
print(f"Updated {cursor.rowcount} rows")

# DELETE
cursor.execute('''
    DELETE FROM Sales 
    WHERE Product = 'Test Product'
''')
conn.commit()
print(f"Deleted {cursor.rowcount} rows")

# --- 3.9 READING BACK TO PANDAS ---
print("\n3.9 READING BACK TO PANDAS")

# Read entire table
df_from_db = pd.read_sql_query("SELECT * FROM Sales", conn)
print(f"\nRead {len(df_from_db)} rows from database")

# Read with query
df_2023 = pd.read_sql_query('''
    SELECT * FROM Sales 
    WHERE strftime('%Y', Date) = '2023'
''', conn)
print(f"2023 data: {len(df_2023)} rows")

# Close connection
conn.close()
print("\nDatabase connection closed")

# ============================================================================
# SECTION 4: PYTORCH NEURAL NETWORKS
# ============================================================================

print("\n" + "=" * 80)
print("SECTION 4: PYTORCH NEURAL NETWORKS")
print("=" * 80)

# --- 4.1 NEURAL NETWORK DEFINITION ---
print("\n4.1 NEURAL NETWORK DEFINITION")

# Simple feedforward network
class SimpleNN(nn.Module):
    def __init__(self, input_size=10, hidden1=5, hidden2=3, output_size=1):
        super(SimpleNN, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden1)
        self.fc2 = nn.Linear(hidden1, hidden2)
        self.fc3 = nn.Linear(hidden2, output_size)
    
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = torch.sigmoid(self.fc3(x))
        return x

# Multi-class classification network
class MultiClassNN(nn.Module):
    def __init__(self, input_size=20, hidden_size=10, num_classes=3):
        super(MultiClassNN, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, num_classes)
    
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.softmax(self.fc2(x), dim=1)  # For multi-class
        return x

# Deep network with dropout
class DeepNN(nn.Module):
    def __init__(self):
        super(DeepNN, self).__init__()
        self.fc1 = nn.Linear(10, 20)
        self.dropout1 = nn.Dropout(0.2)
        self.fc2 = nn.Linear(20, 15)
        self.dropout2 = nn.Dropout(0.2)
        self.fc3 = nn.Linear(15, 10)
        self.fc4 = nn.Linear(10, 1)
    
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = self.dropout1(x)
        x = torch.relu(self.fc2(x))
        x = self.dropout2(x)
        x = torch.relu(self.fc3(x))
        x = torch.sigmoid(self.fc4(x))
        return x

print("Neural network classes defined")

# --- 4.2 MODEL INITIALIZATION ---
print("\n4.2 MODEL INITIALIZATION")

# Create model instance
model = SimpleNN(input_size=10, hidden1=5, hidden2=3, output_size=1)
print(f"Model: {model}")

# Print model architecture
print("\nModel architecture:")
for name, param in model.named_parameters():
    print(f"{name}: {param.shape}")

# Count parameters
total_params = sum(p.numel() for p in model.parameters())
trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
print(f"\nTotal parameters: {total_params}")
print(f"Trainable parameters: {trainable_params}")

# --- 4.3 LOSS FUNCTIONS ---
print("\n4.3 LOSS FUNCTIONS")

# Mean Squared Error (for regression)
mse_loss = nn.MSELoss()

# Binary Cross Entropy (for binary classification)
bce_loss = nn.BCELoss()

# Cross Entropy (for multi-class classification)
ce_loss = nn.CrossEntropyLoss()

# Mean Absolute Error
mae_loss = nn.L1Loss()

print("Loss functions initialized")

# --- 4.4 OPTIMIZERS ---
print("\n4.4 OPTIMIZERS")

# Stochastic Gradient Descent
sgd_optimizer = optim.SGD(model.parameters(), lr=0.01)

# SGD with momentum
sgd_momentum = optim.SGD(model.parameters(), lr=0.01, momentum=0.9)

# Adam optimizer (adaptive learning rate)
adam_optimizer = optim.Adam(model.parameters(), lr=0.001)

# RMSprop
rmsprop_optimizer = optim.RMSprop(model.parameters(), lr=0.001)

print("Optimizers initialized")

# --- 4.5 DATA GENERATION ---
print("\n4.5 DATA GENERATION")

# Random data for regression
X_train = torch.randn(100, 10)  # 100 samples, 10 features
y_train = torch.randn(100, 1)   # 100 target values

# Binary classification data
X_binary = torch.randn(200, 10)
y_binary = torch.randint(0, 2, (200, 1)).float()

# Multi-class classification data
X_multi = torch.randn(150, 20)
y_multi = torch.randint(0, 3, (150,))  # 3 classes

# Create simple dataset
def create_linear_data(n_samples=100, n_features=10, noise=0.1):
    X = torch.randn(n_samples, n_features)
    true_weights = torch.randn(n_features, 1)
    y = X @ true_weights + noise * torch.randn(n_samples, 1)
    return X, y

X_linear, y_linear = create_linear_data(100, 10)
print(f"Generated data: X shape {X_train.shape}, y shape {y_train.shape}")

# --- 4.6 TRAINING LOOP ---
print("\n4.6 TRAINING LOOP")

# Reinitialize model and optimizer
model = SimpleNN()
criterion = nn.MSELoss()
optimizer = optim.SGD(model.parameters(), lr=0.01)

# Training configuration
num_epochs = 20
losses = []

print("\nTraining started...")
for epoch in range(num_epochs):
    # Forward pass
    model.train()  # Set model to training mode
    optimizer.zero_grad()  # Clear gradients
    
    outputs = model(X_train)
    loss = criterion(outputs, y_train)
    
    # Backward pass
    loss.backward()
    
    # Update weights
    optimizer.step()
    
    # Record loss
    losses.append(loss.item())
    
    if (epoch + 1) % 5 == 0:
        print(f"Epoch [{epoch+1}/{num_epochs}], Loss: {loss.item():.4f}")

print("Training completed")

# --- 4.7 EVALUATION ---
print("\n4.7 EVALUATION")

# Set model to evaluation mode
model.eval()

# Make predictions (disable gradient computation)
with torch.no_grad():
    predictions = model(X_train)
    eval_loss = criterion(predictions, y_train)
    print(f"Evaluation loss: {eval_loss.item():.4f}")

# Calculate accuracy for classification
def calculate_accuracy(outputs, labels):
    predicted = (outputs > 0.5).float()
    correct = (predicted == labels).sum().item()
    total = labels.size(0)
    return 100 * correct / total

# --- 4.8 VISUALIZATION ---
print("\n4.8 TRAINING VISUALIZATION")

plt.figure(figsize=(10, 6))
plt.plot(range(1, num_epochs + 1), losses, marker='o', linewidth=2, markersize=6)
plt.title('Training Loss Over Epochs', fontsize=16, fontweight='bold')
plt.xlabel('Epoch', fontsize=12)
plt.ylabel('Loss', fontsize=12)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('training_loss.png', dpi=300, bbox_inches='tight')
plt.close()

print("Training loss plot saved")

# --- 4.9 SAVING AND LOADING MODELS ---
print("\n4.9 SAVING AND LOADING MODELS")

# Save entire model
torch.save(model, 'complete_model.pth')

# Save only state dict (recommended)
torch.save(model.state_dict(), 'model_weights.pth')

# Save training checkpoint
checkpoint = {
    'epoch': num_epochs,
    'model_state_dict': model.state_dict(),
    'optimizer_state_dict': optimizer.state_dict(),
    'loss': losses[-1]
}
torch.save(checkpoint, 'checkpoint.pth')

# Load model
loaded_model = SimpleNN()
loaded_model.load_state_dict(torch.load('model_weights.pth'))
loaded_model.eval()

# Load checkpoint
checkpoint = torch.load('checkpoint.pth')
loaded_model.load_state_dict(checkpoint['model_state_dict'])
optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
epoch = checkpoint['epoch']
loss = checkpoint['loss']

print(f"Model loaded from epoch {epoch} with loss {loss:.4f}")

# --- 4.10 DIFFERENT ACTIVATION FUNCTIONS ---
print("\n4.10 ACTIVATION FUNCTIONS")

# Network with different activations
class ActivationNN(nn.Module):
    def __init__(self):
        super(ActivationNN, self).__init__()
        self.fc1 = nn.Linear(10, 8)
        self.fc2 = nn.Linear(8, 6)
        self.fc3 = nn.Linear(6, 4)
        self.fc4 = nn.Linear(4, 1)
    
    def forward(self, x):
        x = torch.relu(self.fc1(x))      # ReLU
        x = torch.tanh(self.fc2(x))      # Tanh
        x = torch.sigmoid(self.fc3(x))   # Sigmoid
        x = self.fc4(x)                  # No activation (linear)
        return x

activation_model = ActivationNN()
print("Activation model created")

# ============================================================================
# SECTION 5: COMPLETE WORKFLOW EXAMPLE
# ============================================================================

print("\n" + "=" * 80)
print("SECTION 5: COMPLETE WORKFLOW EXAMPLE")
print("=" * 80)

# Load data
df_complete = pd.read_csv('sales_data.csv', parse_dates=['Date'], dayfirst=True)

# Clean data
df_complete.fillna({
    'Product': 'Unknown',
    'Quantity': 0,
    'Price': 0.0,
    'Total': 0.0
}, inplace=True)

# Validate and correct
df_complete['Total'] = df_complete['Quantity'] * df_complete['Price']

# Extract date features
df_complete['Year'] = df_complete['Date'].dt.year
df_complete['Month'] = df_complete['Date'].dt.to_period('M')

# Filter 2023 data
df_2023_complete = df_complete[df_complete['Year'] == 2023]

# Aggregate data
product_summary = df_2023_complete.groupby('Product').agg({
    'Quantity': 'sum',
    'Total': 'sum'
}).sort_values('Total', ascending=False)

monthly_summary = df_2023_complete.groupby('Month')['Total'].sum()

print("\nProduct Summary 2023:")
print(product_summary)

# Visualize
fig, axes = plt.subplots(1, 2, figsize=(15, 5))

product_summary['Quantity'].plot(kind='bar', ax=axes[0], color='steelblue')
axes[0].set_title('Product Sales Distribution 2023')
axes[0].set_ylabel('Quantity')

monthly_summary.plot(kind='line', ax=axes[1], marker='o', color='green')
axes[1].set_title('Monthly Sales Trend 2023')
axes[1].set_ylabel('Total Sales')

plt.tight_layout()
plt.savefig('complete_analysis.png', dpi=300)
plt.close()

# Save to database
conn_complete = sqlite3.connect('CompleteAnalysis.db')
df_2023_complete['Date_str'] = df_2023_complete['Date'].dt.strftime('%Y-%m-%d')

# Create and populate table
df_2023_complete.to_sql('Sales2023', conn_complete, if_exists='replace', index=False)

# Query
query_result = pd.read_sql_query('''
    SELECT Product, SUM(Quantity) as TotalQty, SUM(Total) as TotalSales
    FROM Sales2023
    GROUP BY Product
    ORDER BY TotalSales DESC
''', conn_complete)

print("\nDatabase Query Results:")
print(query_result)

conn_complete.close()

print("\nComplete workflow finished successfully!")

# ============================================================================
# SECTION 6: COMMON PATTERNS AND TRICKS
# ============================================================================

print("\n" + "=" * 80)
print("SECTION 6: COMMON PATTERNS AND TRICKS")
print("=" * 80)

# --- 6.1 PANDAS TRICKS ---
print("\n6.1 PANDAS TRICKS")

# Chain operations
result = (df
    .query('Year == 2023')
    .groupby('Product')['Total']
    .sum()
    .sort_values(ascending=False)
    .head(5))
print("Top 5 products (chained):")
print(result)

# Pivot tables
pivot = df.pivot_table(
    values='Total',
    index='Product',
    columns=df['Date'].dt.month,
    aggfunc='sum',
    fill_value=0
)
print("\nPivot table:")
print(pivot.head())

# Apply custom function
df['Total_Category'] = df['Total'].apply(lambda x: 'High' if x > 100 else 'Low')
print("\nWith categories:")
print(df[['Product', 'Total', 'Total_Category']].head())

# --- 6.2 DATE TRICKS ---
print("\n6.2 DATE TRICKS")

# Get first and last date
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")

# Get records from last 30 days of data
last_date = df['Date'].max()
recent_data = df[df['Date'] >= (last_date - pd.Timedelta(days=30))]
print(f"Recent records: {len(recent_data)}")

# Resample to different frequencies (requires datetime index)
df_indexed = df.set_index('Date')
weekly_sales = df_indexed['Total'].resample('W').sum()
print("\nWeekly sales:")
print(weekly_sales.head())

# --- 6.3 SQLITE TRICKS ---
print("\n6.3 SQLITE TRICKS")

conn_tricks = sqlite3.connect(':memory:')  # In-memory database

# Create and populate quickly
df.to_sql('TempSales', conn_tricks, if_exists='replace', index=False)

# Use SQL with pandas for complex queries
complex_query = '''
    SELECT 
        strftime('%Y-%m', Date) as YearMonth,
        Product,
        COUNT(*) as TransCount,
        SUM(Total) as Sales,
        ROUND(AVG(Total), 2) as AvgSale
    FROM TempSales
    WHERE Total > 50
    GROUP BY YearMonth, Product
    HAVING COUNT(*) > 2
    ORDER BY YearMonth, Sales DESC
'''
complex_result = pd.read_sql_query(complex_query, conn_tricks)
print("\nComplex query result:")
print(complex_result.head())

conn_tricks.close()

# --- 6.4 PYTORCH TRICKS ---
print("\n6.4 PYTORCH TRICKS")

# Check CUDA availability
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Using device: {device}")

# Move model and data to device
model_device = SimpleNN().to(device)
X_device = torch.randn(50, 10).to(device)

# Batch processing
def create_batches(X, y, batch_size=10):
    for i in range(0, len(X), batch_size):
        yield X[i:i+batch_size], y[i:i+batch_size]

# Mini-batch training
model_batch = SimpleNN()
optimizer_batch = optim.Adam(model_batch.parameters(), lr=0.001)
criterion_batch = nn.MSELoss()

X_batch = torch.randn(100, 10)
y_batch = torch.randn(100, 1)

for epoch in range(5):
    epoch_loss = 0
    batch_count = 0
    
    for X_mini, y_mini in create_batches(X_batch, y_batch, batch_size=10):
        optimizer_batch.zero_grad()
        outputs = model_batch(X_mini)
        loss = criterion_batch(outputs, y_mini)
        loss.backward()
        optimizer_batch.step()
        
        epoch_loss += loss.item()
        batch_count += 1
    
    avg_loss = epoch_loss / batch_count
    print(f"Epoch {epoch+1}, Avg Loss: {avg_loss:.4f}")

# --- 6.5 VISUALIZATION TRICKS ---
print("\n6.5 VISUALIZATION TRICKS")

# Set style
plt.style.use('seaborn-v0_8-darkgrid')

# Create figure with custom layout
fig = plt.figure(figsize=(15, 10))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# Add subplots in custom positions
ax1 = fig.add_subplot(gs[0, :])  # Top row, all columns
ax2 = fig.add_subplot(gs[1, :2])  # Middle row, first 2 columns
ax3 = fig.add_subplot(gs[1, 2])   # Middle row, last column
ax4 = fig.add_subplot(gs[2, :])   # Bottom row, all columns

# Plot different visualizations
monthly_sales.plot(kind='line', ax=ax1, title='Sales Trend', marker='o')
product_sales.plot(kind='bar', ax=ax2, title='Product Distribution')
product_distribution.plot(kind='pie', ax=ax3, title='Sales Share', autopct='%1.0f%%')
df['Total'].hist(ax=ax4, bins=20, edgecolor='black')
ax4.set_title('Sales Distribution')

plt.savefig('advanced_layout.png', dpi=300, bbox_inches='tight')
plt.close()

# Custom colors and styling
colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
product_sales.plot(kind='bar', color=colors, edgecolor='black', linewidth=1.5)
plt.title('Custom Styled Bar Chart', fontsize=16, pad=20)
plt.xlabel('Product', fontsize=12)
plt.ylabel('Quantity', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.close()

print("Visualization tricks completed")

# ============================================================================
# SECTION 7: ERROR HANDLING AND VALIDATION
# ============================================================================

print("\n" + "=" * 80)
print("SECTION 7: ERROR HANDLING AND VALIDATION")
print("=" * 80)

# --- 7.1 FILE OPERATIONS ---
print("\n7.1 FILE ERROR HANDLING")

try:
    df_test = pd.read_csv('sales_data.csv')
    print("File loaded successfully")
except FileNotFoundError:
    print("Error: File not found!")
except pd.errors.EmptyDataError:
    print("Error: File is empty!")
except Exception as e:
    print(f"Error loading file: {e}")

# --- 7.2 DATA VALIDATION ---
print("\n7.2 DATA VALIDATION")

# Check for required columns
required_columns = ['Date', 'Product', 'Quantity', 'Price', 'Total']
missing_columns = [col for col in required_columns if col not in df.columns]
if missing_columns:
    print(f"Warning: Missing columns: {missing_columns}")
else:
    print("All required columns present")

# Validate data types
def validate_numeric_column(df, column):
    try:
        df[column] = pd.to_numeric(df[column], errors='coerce')
        null_count = df[column].isnull().sum()
        if null_count > 0:
            print(f"Warning: {null_count} non-numeric values in {column}")
        return True
    except Exception as e:
        print(f"Error validating {column}: {e}")
        return False

validate_numeric_column(df, 'Quantity')
validate_numeric_column(df, 'Price')

# --- 7.3 DATABASE ERROR HANDLING ---
print("\n7.3 DATABASE ERROR HANDLING")

try:
    conn_error = sqlite3.connect('test.db')
    cursor_error = conn_error.cursor()
    
    cursor_error.execute('''
        CREATE TABLE IF NOT EXISTS TestTable (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    ''')
    
    # Try to insert duplicate
    try:
        cursor_error.execute("INSERT INTO TestTable (id, name) VALUES (1, 'Test')")
        cursor_error.execute("INSERT INTO TestTable (id, name) VALUES (1, 'Duplicate')")
    except sqlite3.IntegrityError:
        print("Duplicate key prevented")
    
    conn_error.commit()
    conn_error.close()
    
except sqlite3.Error as e:
    print(f"Database error: {e}")
finally:
    if 'conn_error' in locals():
        conn_error.close()

# --- 7.4 PYTORCH ERROR HANDLING ---
print("\n7.4 PYTORCH ERROR HANDLING")

try:
    # Dimension mismatch
    model_error = SimpleNN(input_size=10)
    X_wrong = torch.randn(5, 8)  # Wrong input size
    output = model_error(X_wrong)
except RuntimeError as e:
    print(f"Model error caught: Size mismatch")

# Gradient checking
model_grad = SimpleNN()
X_grad = torch.randn(10, 10, requires_grad=True)
y_grad = model_grad(X_grad)

if X_grad.grad is None:
    print("No gradient computed yet")

y_grad.sum().backward()
if X_grad.grad is not None:
    print("Gradient computed successfully")

# ============================================================================
# SECTION 8: PERFORMANCE TIPS
# ============================================================================

print("\n" + "=" * 80)
print("SECTION 8: PERFORMANCE TIPS")
print("=" * 80)

# --- 8.1 PANDAS PERFORMANCE ---
print("\n8.1 PANDAS PERFORMANCE")

import time

# Vectorized operations vs loops
df_perf = df.copy()

# Slow: Loop
start = time.time()
for i in range(len(df_perf)):
    df_perf.loc[i, 'Total_Slow'] = df_perf.loc[i, 'Quantity'] * df_perf.loc[i, 'Price']
loop_time = time.time() - start

# Fast: Vectorized
start = time.time()
df_perf['Total_Fast'] = df_perf['Quantity'] * df_perf['Price']
vector_time = time.time() - start

print(f"Loop time: {loop_time:.4f}s")
print(f"Vectorized time: {vector_time:.4f}s")
print(f"Speedup: {loop_time/vector_time:.2f}x")

# Use categorical for repeated strings
df_cat = df.copy()
df_cat['Product'] = df_cat['Product'].astype('category')
print(f"\nMemory reduction with categorical: {df['Product'].memory_usage(deep=True) / df_cat['Product'].memory_usage(deep=True):.2f}x")

# --- 8.2 DATABASE PERFORMANCE ---
print("\n8.2 DATABASE PERFORMANCE")

conn_perf = sqlite3.connect(':memory:')
cursor_perf = conn_perf.cursor()

cursor_perf.execute('''
    CREATE TABLE PerfTest (
        id INTEGER PRIMARY KEY,
        value INTEGER
    )
''')

# Slow: Individual inserts
start = time.time()
for i in range(100):
    cursor_perf.execute("INSERT INTO PerfTest (value) VALUES (?)", (i,))
conn_perf.commit()
individual_time = time.time() - start

# Fast: Batch insert
cursor_perf.execute("DELETE FROM PerfTest")
start = time.time()
cursor_perf.executemany("INSERT INTO PerfTest (value) VALUES (?)", [(i,) for i in range(100)])
conn_perf.commit()
batch_time = time.time() - start

print(f"Individual inserts: {individual_time:.4f}s")
print(f"Batch insert: {batch_time:.4f}s")
print(f"Speedup: {individual_time/batch_time:.2f}x")

# Create index for faster queries
cursor_perf.execute("CREATE INDEX idx_value ON PerfTest(value)")
conn_perf.commit()
print("Index created for faster queries")

conn_perf.close()

# --- 8.3 PYTORCH PERFORMANCE ---
print("\n8.3 PYTORCH PERFORMANCE")

# Use appropriate data types
X_float32 = torch.randn(1000, 100, dtype=torch.float32)
X_float64 = torch.randn(1000, 100, dtype=torch.float64)

print(f"Float32 memory: {X_float32.element_size() * X_float32.nelement() / 1024:.2f} KB")
print(f"Float64 memory: {X_float64.element_size() * X_float64.nelement() / 1024:.2f} KB")

# Disable gradient when not needed
with torch.no_grad():
    # Faster inference, less memory
    model_infer = SimpleNN()
    X_infer = torch.randn(100, 10)
    predictions = model_infer(X_infer)
    print("Inference without gradient tracking")

print("\n" + "=" * 80)
print("CHEATSHEET COMPLETE!")
print("=" * 80)
print("\nKey Takeaways:")
print("1. Use vectorized operations in Pandas for speed")
print("2. Parse dates when loading CSV for easier manipulation")
print("3. Use executemany() for batch database inserts")
print("4. Always use try-except for file and database operations")
print("5. Set model to eval() mode for inference in PyTorch")
print("6. Use appropriate aggregation functions: sum(), mean(), count()")
print("7. Filter dates in SQL with strftime('%Y', Date)")
print("8. Record losses during training for visualization")
print("9. Use plt.tight_layout() for better plot spacing")
print("10. Always close database connections when done")
print("\nGood luck with your exam!")
print("=" * 80)
