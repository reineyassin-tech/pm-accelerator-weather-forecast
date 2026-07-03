import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import mean_absolute_error
 
df = pd.read_csv('Cleaned_Weather_Data.csv')
df['last_updated'] = pd.to_datetime(df['last_updated'])
 
LOCATION = 'London'
loc_df = (
    df[df['location_name'] == LOCATION]
    .sort_values('last_updated')
    .reset_index(drop=True)
)
 
if loc_df.empty:
    raise ValueError(f"No records found for location '{LOCATION}'. Check location_name spelling.")
 
loc_df['forecast'] = loc_df['temperature_celsius'].rolling(window=5).mean()
 
df_eval = loc_df.dropna(subset=['forecast'])
mae = mean_absolute_error(df_eval['temperature_celsius'], df_eval['forecast'])
print(f"[{LOCATION}] Moving Average Forecast MAE: {mae:.2f} °C")
 
plt.figure(figsize=(12, 5))
plt.plot(loc_df['last_updated'], loc_df['temperature_celsius'], label='Actual Temp')
plt.plot(loc_df['last_updated'], loc_df['forecast'], label='Moving Avg Forecast', linestyle='--')
plt.title(f'Temperature Forecast – {LOCATION}')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.legend()
plt.tight_layout()
plt.savefig('forecast.png')
 
print("Forecast plot saved as 'forecast.png'.")