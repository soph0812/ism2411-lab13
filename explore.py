
# SELF-ASSESSMENT
# 1. A boolean filter checks which rows meet a condition
# and only returns the rows that are True.
# 2. df["revenue"] returns a Series, while
# df[["revenue"]] returns a DataFrame.
# This matters when selecting and working with columns.
# 3. Pandas makes it easier to organize, filter, and
# analyze large amounts of data quickly.


import pandas as pd

# EXERCISE 1: Load it
df = pd.read_csv('data/retail_sales.csv')

print("EXERCISE 1")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# EXERCISE 2: Filter by region
south = df[df['region'] == 'South']

print("\nEXERCISE 2")
print(len(south))
print(south.head())


# EXERCISE 3: Top 5 by revenue
print("\nEXERCISE 3")
print(df.sort_values('revenue', ascending=False).head(5))


# EXERCISE 4: Two-condition filter
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("\nEXERCISE 4")
print(len(big_south))
print(big_south.head())


# EXERCISE 5: A new column
df['per_unit'] = df['revenue'] / df['quantity']

print("\nEXERCISE 5")
print(df.head())
print(df['per_unit'].mean())


# EXERCISE 6: Unique values
print("\nEXERCISE 6")
print(df['region'].unique())
print(df['region'].value_counts())


# EXERCISE 7: Select columns
selected = df[['region', 'product', 'revenue']]

print("\nEXERCISE 7")
print(selected.shape)


# EXERCISE 8: Save
df.to_csv('data/explored.csv', index=False)

print("\nEXERCISE 8")
print("File saved successfully!")