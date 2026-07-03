import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
 
df = pd.read_csv('Cleaned_Weather_Data.csv')
features = ['latitude', 'longitude', 'humidity', 'cloud', 'pressure_mb']
X = df[features]
y = df['temperature_celsius'] 
 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
 

importance_model = RandomForestRegressor(n_estimators=100, random_state=42)
importance_model.fit(X, y)
importance = pd.DataFrame({'feature': features, 'importance': importance_model.feature_importances_})
print("--- Feature Importance ---")
print(importance.sort_values(by='importance', ascending=False))
 

model1 = RandomForestRegressor(n_estimators=100, random_state=42)
model1.fit(X_train, y_train)
rf_pred = model1.predict(X_test)
 

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
 
model2 = LinearRegression()
model2.fit(X_train_scaled, y_train)
lr_pred = model2.predict(X_test_scaled)
 
ensemble_pred = (rf_pred + lr_pred) / 2
 
print(f"Random Forest MAE:      {mean_absolute_error(y_test, rf_pred):.2f} °C")
print(f"Linear Regression MAE:  {mean_absolute_error(y_test, lr_pred):.2f} °C")
print(f"Ensemble Model MAE:     {mean_absolute_error(y_test, ensemble_pred):.2f} °C")
