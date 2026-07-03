import pandas as pd

df = pd.read_csv('Cleaned_Weather_Data.csv')

cols = ['temperature_celsius', 'air_quality_PM2.5', 'air_quality_Carbon_Monoxide', 'humidity']
correlation = df[cols].corr()

print("--- Environmental Correlation Matrix ---")
print(correlation)