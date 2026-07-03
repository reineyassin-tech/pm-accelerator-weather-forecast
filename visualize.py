import pandas as pd
import matplotlib.pyplot as plt
 
df = pd.read_csv('Cleaned_Weather_Data.csv')
df['last_updated'] = pd.to_datetime(df['last_updated'])
 
LOCATION = 'London'
loc_df = df[df['location_name'] == LOCATION].sort_values('last_updated')
 
if loc_df.empty:
    raise ValueError(f"No records found for location '{LOCATION}'. Check location_name spelling.")
 
plt.figure(figsize=(12, 5))
plt.plot(loc_df['last_updated'], loc_df['temperature_celsius'], color='red')
plt.title(f'Temperature Trend – {LOCATION}')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.tight_layout()
plt.savefig('temp_trend.png')
 
plt.figure(figsize=(12, 5))
plt.plot(loc_df['last_updated'], loc_df['precip_mm'], color='blue')
plt.title(f'Precipitation Trend – {LOCATION}')
plt.xlabel('Date')
plt.ylabel('Precipitation (mm)')
plt.tight_layout()
plt.savefig('precip_trend.png')
 
print(f"Visuals saved for {LOCATION} ({len(loc_df)} daily records) as "
      f"'temp_trend.png' and 'precip_trend.png'.")