import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('Cleaned_Weather_Data.csv')
df['last_updated'] = pd.to_datetime(df['last_updated'])

df['z_score'] = (df['temperature_celsius'] - df['temperature_celsius'].mean()) / df['temperature_celsius'].std()
df['is_anomaly'] = df['z_score'].abs() > 3

spatial_analysis = df.groupby('country')[['temperature_celsius', 'precip_mm']].mean()
print("--- Geographical Patterns ---")
print(spatial_analysis.head())

df['month'] = df['last_updated'].dt.month
seasonal_pattern = df.groupby('month')['temperature_celsius'].mean()

plt.figure(figsize=(8, 4))
seasonal_pattern.plot(kind='line', marker='o', color='green')
plt.title('Average Seasonal Temperature Patterns')
plt.xlabel('Month')
plt.ylabel('Average Temperature (°C)')
plt.savefig('climate_seasonal_pattern.png')

df.to_csv('Advanced_Analyzed_Data.csv', index=False)
print("Advanced EDA, Spatial Patterns, and Climate Analysis completed.")