# TASK 3: Data Visualization
# Transform raw data into charts, graphs, and dashboards

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Sample raw data
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Sales': [250, 320, 290, 410, 360, 480],
    'Profit': [50, 70, 65, 120, 100, 150]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# -----------------------------
# 1. Line chart (Sales Trend)
plt.figure(figsize=(8,5))
plt.plot(df['Month'], df['Sales'], marker='o', color='b', label='Sales')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.legend()
plt.show()

# -----------------------------
# 2. Bar chart (Profit per Month)
plt.figure(figsize=(8,5))
sns.barplot(x='Month', y='Profit', data=df, palette='viridis')
plt.title('Monthly Profit')
plt.show()

# -----------------------------
# 3. Combined visualization (Sales vs Profit)
plt.figure(figsize=(8,5))
sns.lineplot(x='Month', y='Sales', data=df, marker='o', label='Sales')
sns.lineplot(x='Month', y='Profit', data=df, marker='o', label='Profit')
plt.title('Sales vs Profit Trend')
plt.legend()
plt.show()

# -----------------------------
# 4. Dashboard-style scatter plot
plt.figure(figsize=(8,5))
sns.scatterplot(x='Sales', y='Profit', data=df, hue='Month', s=100, palette='tab10')
plt.title('Sales vs Profit Relationship')
plt.show()