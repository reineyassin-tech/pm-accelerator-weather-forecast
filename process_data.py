import pandas as pd
 
df = pd.read_csv('GlobalWeatherRepository.csv')
 
if df.isnull().sum().sum() > 0:
    df = df.dropna()
 
df['last_updated'] = pd.to_datetime(df['last_updated'])
 
outlier_cols = ['temperature_celsius', 'precip_mm', 'humidity', 'pressure_mb', 'wind_kph']
for col in outlier_cols:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    df[col] = df[col].clip(lower=lower, upper=upper)
 

df.to_csv('Cleaned_Weather_Data.csv', index=False)
 
print(f"Data cleaned: missing values handled, outliers capped on {outlier_cols}.")
print("Saved as 'Cleaned_Weather_Data.csv' (real-world units, ready for EDA/forecasting).")