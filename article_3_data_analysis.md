# Data Analysis with Pandas: From Zero to Hero

Pandas is the Swiss Army knife of data analysis in Python. Whether you're cleaning messy data, performing complex transformations, or preparing data for machine learning, Pandas has you covered. This guide takes you from beginner to advanced user.

## Getting Started

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
```

## Loading Data

### From CSV

```python
# Basic loading
df = pd.read_csv('data.csv')

# With options
df = pd.read_csv(
    'data.csv',
    encoding='utf-8',
    parse_dates=['date_column'],
    na_values=['NA', 'N/A', ''],
    usecols=['col1', 'col2', 'col3']
)
```

### From Excel

```python
# Single sheet
df = pd.read_excel('data.xlsx', sheet_name='Sheet1')

# Multiple sheets
all_sheets = pd.read_excel('data.xlsx', sheet_name=None)
```

### From SQL Database

```python
import sqlite3

conn = sqlite3.connect('database.db')
df = pd.read_sql_query('SELECT * FROM table_name', conn)
conn.close()
```

## Exploring Your Data

### Quick Overview

```python
# Shape
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

# First/last rows
df.head(10)
df.tail(5)

# Data types
df.dtypes

# Summary statistics
df.describe()

# Memory usage
df.info(memory_usage='deep')
```

### Checking for Missing Values

```python
# Count missing values per column
missing = df.isnull().sum()
print(missing[missing > 0])

# Percentage of missing values
missing_pct = (df.isnull().sum() / len(df)) * 100
print(missing_pct[missing_pct > 0])

# Visualize missing values
plt.figure(figsize=(10, 6))
sns.heatmap(df.isnull(), cbar=False, cmap='viridis')
plt.title('Missing Values Heatmap')
plt.show()
```

## Data Cleaning

### Handling Missing Values

```python
# Drop rows with any missing values
df_clean = df.dropna()

# Drop rows where specific columns are missing
df_clean = df.dropna(subset=['important_col1', 'important_col2'])

# Fill missing values
df['age'] = df['age'].fillna(df['age'].median())
df['category'] = df['category'].fillna('Unknown')

# Forward/backward fill (for time series)
df['value'] = df['value'].fillna(method='ffill')
df['value'] = df['value'].fillna(method='bfill')

# Interpolation
df['value'] = df['value'].interpolate(method='linear')
```

### Removing Duplicates

```python
# Check for duplicates
print(f"Duplicate rows: {df.duplicated().sum()}")

# Remove duplicates
df_unique = df.drop_duplicates()

# Remove duplicates based on specific columns
df_unique = df.drop_duplicates(subset=['id', 'date'])
```

### Data Type Conversion

```python
# Convert to datetime
df['date'] = pd.to_datetime(df['date'])

# Convert to numeric
df['price'] = pd.to_numeric(df['price'], errors='coerce')

# Convert to category (saves memory)
df['status'] = df['status'].astype('category')

# Convert to string
df['id'] = df['id'].astype(str)
```

## Data Transformation

### Filtering Data

```python
# Single condition
high_prices = df[df['price'] > 100]

# Multiple conditions (AND)
filtered = df[(df['price'] > 100) & (df['category'] == 'Electronics')]

# Multiple conditions (OR)
filtered = df[(df['price'] > 100) | (df['rating'] > 4.5)]

# Using query() method (more readable)
filtered = df.query('price > 100 and category == "Electronics"')

# String operations
contains_word = df[df['description'].str.contains('python', case=False)]
```

### Creating New Columns

```python
# Simple calculation
df['total'] = df['price'] * df['quantity']

# Conditional column
df['price_category'] = np.where(
    df['price'] > 100, 'High',
    np.where(df['price'] > 50, 'Medium', 'Low')
)

# Using apply()
def categorize_price(price):
    if price > 100:
        return 'High'
    elif price > 50:
        return 'Medium'
    else:
        return 'Low'

df['price_category'] = df['price'].apply(categorize_price)

# Extract from datetime
df['year'] = df['date'].dt.year
df['month'] = df['date'].dt.month
df['day_of_week'] = df['date'].dt.day_name()
```

### String Operations

```python
# Convert to lowercase
df['name'] = df['name'].str.lower()

# Remove whitespace
df['name'] = df['name'].str.strip()

# Replace characters
df['phone'] = df['phone'].str.replace(r'[^\d]', '', regex=True)

# Split column
df[['first_name', 'last_name']] = df['full_name'].str.split(' ', expand=True)

# Extract with regex
df['email_domain'] = df['email'].str.extract(r'@(\w+\.\w+)')
```

## Aggregation and Grouping

### Basic Grouping

```python
# Single aggregation
df.groupby('category')['price'].mean()

# Multiple aggregations
df.groupby('category').agg({
    'price': ['mean', 'median', 'std'],
    'quantity': 'sum',
    'rating': 'max'
})

# Named aggregations (Pandas 0.25+)
df.groupby('category').agg(
    avg_price=('price', 'mean'),
    total_quantity=('quantity', 'sum'),
    max_rating=('rating', 'max')
)
```

### Pivot Tables

```python
# Basic pivot table
pivot = pd.pivot_table(
    df,
    values='sales',
    index='category',
    columns='month',
    aggfunc='sum'
)

# Multiple aggregations
pivot = pd.pivot_table(
    df,
    values='sales',
    index='category',
    columns='month',
    aggfunc={'sales': ['sum', 'mean'], 'quantity': 'sum'}
)

# With margins (totals)
pivot = pd.pivot_table(
    df,
    values='sales',
    index='category',
    columns='month',
    aggfunc='sum',
    margins=True
)
```

### Cross Tabulation

```python
# Count frequencies
cross = pd.crosstab(df['category'], df['status'])

# With percentages
cross_pct = pd.crosstab(df['category'], df['status'], normalize='index') * 100

# With margins
cross = pd.crosstab(df['category'], df['status'], margins=True)
```

## Merging and Joining

### Concatenation

```python
# Vertical concatenation (stacking)
df_combined = pd.concat([df1, df2], axis=0)

# Horizontal concatenation (side by side)
df_combined = pd.concat([df1, df2], axis=1)

# With keys (multi-index)
df_combined = pd.concat([df1, df2], keys=['dataset1', 'dataset2'])
```

### Merging

```python
# Inner join (default)
merged = pd.merge(df1, df2, on='id')

# Left join
merged = pd.merge(df1, df2, on='id', how='left')

# Right join
merged = pd.merge(df1, df2, on='id', how='right')

# Outer join
merged = pd.merge(df1, df2, on='id', how='outer')

# Merge on different column names
merged = pd.merge(df1, df2, left_on='user_id', right_on='id')

# Merge on multiple columns
merged = pd.merge(df1, df2, on=['id', 'date'])
```

## Time Series Analysis

### Working with Dates

```python
# Set date as index
df.set_index('date', inplace=True)

# Resample to different frequencies
daily = df.resample('D').sum()
weekly = df.resample('W').mean()
monthly = df.resample('M').sum()

# Rolling statistics
df['rolling_mean_7d'] = df['value'].rolling(window=7).mean()
df['rolling_std_30d'] = df['value'].rolling(window=30).std()

# Lag features
df['value_lag_1'] = df['value'].shift(1)
df['value_lag_7'] = df['value'].shift(7)

# Percentage change
df['pct_change'] = df['value'].pct_change()
```

## Visualization

### Basic Plots

```python
# Line plot
df.plot(x='date', y='value', kind='line', title='Trend Over Time')
plt.show()

# Bar plot
df['category'].value_counts().plot(kind='bar', title='Category Distribution')
plt.show()

# Histogram
df['price'].plot(kind='hist', bins=30, title='Price Distribution')
plt.show()

# Scatter plot
df.plot(x='price', y='rating', kind='scatter', title='Price vs Rating')
plt.show()

# Box plot
df.boxplot(column='price', by='category')
plt.show()
```

### Advanced Visualizations with Seaborn

```python
# Correlation heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Matrix')
plt.show()

# Pair plot
sns.pairplot(df, hue='category', vars=['price', 'rating', 'quantity'])
plt.show()

# Distribution plot
sns.histplot(data=df, x='price', hue='category', kde=True)
plt.show()

# Count plot
sns.countplot(data=df, x='category', order=df['category'].value_counts().index)
plt.xticks(rotation=45)
plt.show()
```

## Performance Optimization

### Using Categories

```python
# Convert to category type (saves memory for repetitive strings)
df['status'] = df['status'].astype('category')

# Check memory savings
print(f"Memory before: {df['status'].memory_usage(deep=True) / 1024:.2f} KB")
df['status'] = df['status'].astype('category')
print(f"Memory after: {df['status'].memory_usage(deep=True) / 1024:.2f} KB")
```

### Chunking Large Files

```python
# Process large CSV in chunks
chunk_size = 100000
chunks = pd.read_csv('large_file.csv', chunksize=chunk_size)

results = []
for chunk in chunks:
    # Process each chunk
    processed = chunk.groupby('category')['value'].sum()
    results.append(processed)

# Combine results
final_result = pd.concat(results).groupby(level=0).sum()
```

### Using PyArrow

```python
# Faster I/O with PyArrow
df = pd.read_csv('data.csv', engine='pyarrow')
df.to_parquet('data.parquet', engine='pyarrow')

# Read parquet (much faster than CSV)
df = pd.read_parquet('data.parquet')
```

## Exporting Data

### To CSV

```python
# Basic export
df.to_csv('output.csv', index=False)

# With specific columns
df[['col1', 'col2']].to_csv('output.csv', index=False)

# With custom separator
df.to_csv('output.tsv', sep='\t', index=False)

# With compression
df.to_csv('output.csv.gz', index=False, compression='gzip')
```

### To Excel

```python
# Single sheet
df.to_excel('output.xlsx', sheet_name='Sheet1', index=False)

# Multiple sheets
with pd.ExcelWriter('output.xlsx', engine='openpyxl') as writer:
    df1.to_excel(writer, sheet_name='Sheet1', index=False)
    df2.to_excel(writer, sheet_name='Sheet2', index=False)
```

### To JSON

```python
# Records format (default)
df.to_json('output.json', orient='records')

# Split format
df.to_json('output.json', orient='split')

# With indentation
df.to_json('output.json', orient='records', indent=2)
```

## Real-World Example: Sales Analysis

```python
# Load sales data
sales = pd.read_csv('sales_data.csv', parse_dates=['date'])

# Clean data
sales = sales.dropna(subset=['amount', 'customer_id'])
sales['amount'] = pd.to_numeric(sales['amount'], errors='coerce')

# Feature engineering
sales['month'] = sales['date'].dt.month
sales['year'] = sales['date'].dt.year
sales['day_of_week'] = sales['date'].dt.day_name()

# Analysis
monthly_sales = sales.groupby(['year', 'month'])['amount'].sum()
top_customers = sales.groupby('customer_id')['amount'].sum().nlargest(10)
product_performance = sales.groupby('product_category').agg({
    'amount': ['sum', 'mean', 'count'],
    'quantity': 'sum'
})

# Visualization
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

monthly_sales.plot(ax=axes[0, 0], title='Monthly Sales Trend')
top_customers.plot(kind='barh', ax=axes[0, 1], title='Top 10 Customers')
sales['product_category'].value_counts().plot(kind='pie', ax=axes[1, 0], title='Sales by Category')
sns.boxplot(data=sales, x='day_of_week', y='amount', ax=axes[1, 1])
axes[1, 1].set_title('Sales by Day of Week')

plt.tight_layout()
plt.savefig('sales_analysis.png', dpi=300)
plt.show()
```

## Get the Complete Data Analysis Toolkit

This guide covers the fundamentals, but my **Data Analysis Toolkit** includes 12 production-ready scripts with:

- ✅ Advanced data cleaning pipelines
- ✅ Automated EDA (Exploratory Data Analysis)
- ✅ Statistical testing and validation
- ✅ Time series analysis tools
- ✅ Visualization templates
- ✅ Report generation

**Get instant access for just €19:**
[Download Data Analysis Toolkit](https://pantaclementino.github.io/web-security-blog/products.html)

## Conclusion

Pandas is incredibly powerful for data analysis. Master these techniques and you'll be able to handle any dataset efficiently. Remember to always validate your data, handle missing values appropriately, and optimize for performance when working with large datasets.

What's your favorite Pandas trick? Share in the comments!

---

*Tags: #Python #DataAnalysis #Pandas #DataScience #Tutorial*
