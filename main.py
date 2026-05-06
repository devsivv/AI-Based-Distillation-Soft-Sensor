import pandas as pd

# Read CSV file
data = pd.read_csv('distillation_data.csv')

# Show first 5 rows
print(data.head())

import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_csv('distillation_data.csv')

# Show first 5 rows
print(data.head())

# Scatter plot
plt.scatter(data['Reflux'], data['Purity'])

# Axis labels
plt.xlabel('Reflux Ratio')
plt.ylabel('Purity')

# Show graph
plt.show()