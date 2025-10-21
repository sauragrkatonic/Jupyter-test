import pandas as pd
import matplotlib.pyplot as plt

# Sample sales data
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    'Sales': [1200, 1500, 1800, 1700, 2100, 2500, 
              2300, 2600, 3000, 2800, 3200, 3500]
}

# Create DataFrame
df = pd.DataFrame(data)

# Plot line chart
plt.figure(figsize=(10, 6))
plt.plot(df['Month'], df['Sales'], marker='o', linestyle='-', color='b')

# Add titles and labels
plt.title('Monthly Sales Trend', fontsize=16)
plt.xlabel('Month', fontsize=12)
plt.ylabel('Sales (in USD)', fontsize=12)

# Add grid and show
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()

