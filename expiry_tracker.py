import pandas as pd

# Load expiry data
df = pd.read_csv('expiry_data.csv')

# Filter medicines with less than 30 days to expiry
expiring = df[df['expiry_days'] < 30]

print("Medicines expiring soon:")
print(expiring)
