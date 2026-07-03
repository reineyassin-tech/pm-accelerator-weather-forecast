# Global Weather Trend Forecasting
# NOTE [watch the demo video here] https://drive.google.com/file/d/1nkL9uqMq19ONTxU4WzRLJFcVD9kPu8pH/view?usp=sharing

This is my submission for the PM Accelerator data science technical assessment. I used the World Weather Repository dataset from Kaggle to explore global weather patterns and build a few forecasting models, going from basic cleaning/EDA all the way through anomaly detection and model ensembling.

## PM Accelerator Mission

"By making industry-leading tools and education available to individuals from all backgrounds, we level the playing field for future PM leaders."


### What this project does

The dataset has daily weather snapshots for 200+ countries: temperature, precipitation, humidity, air quality, and more. I cleaned it up, looked for trends and patterns, built a simple forecasting model, and then went further with multiple models, an ensemble, anomaly detection, and some spatial/climate analysis.

Dataset: World Weather Repository on Kaggle

Files in this repo

GlobalWeatherRepository.csv: the raw data
process_data.py: cleans the data (missing values, outliers) → outputs Cleaned_Weather_Data.csv
visualize.py: temperature & precipitation trend charts
forecast.py: basic moving-average forecast
advanced_modeling.py: Random Forest vs Linear Regression vs an ensemble, plus feature importance
environmental_analysis.py : how air quality correlates with weather
advanced_eda.py: anomaly detection + spatial/seasonal patterns
requirements.txt


#### How to run it

bashpip install -r requirements.txt
python process_data.py
python visualize.py
python forecast.py
python advanced_modeling.py
python environmental_analysis.py
python advanced_eda.py

process_data.py has to run first since everything else reads from the file it produces. After that, order doesn't really matter.

##### What I did and what I found

- Cleaning: No missing values in the raw data, but I capped outliers on temperature, precipitation, humidity, pressure, and wind using the IQR method so a couple of bad sensor readings wouldn't skew things.

- EDA: I plotted temperature and precipitation over time for London specifically. (First pass at this I'd sorted the whole dataset — every country — by date and just plotted the first 50 rows, which basically jumped between cities and looked like noise. Caught that and fixed it to track one location properly, and you can actually see the seasonal curve now.)

- Basic forecast: A 5-day moving average on temperature. MAE came out to 1.91°C, which honestly is a pretty solid baseline for something this simple.

- Multiple models + ensemble: Tried predicting temperature from latitude, longitude, humidity, cloud cover, and pressure using Random Forest and Linear Regression, then averaged their predictions as an ensemble.

- ModelMAERandom Forest2.13°CLinear Regression5.32°CEnsemble3.32°C

Random Forest did better on its own than the ensemble did — makes sense since temperature doesn't relate to these features in a straight line, so Linear Regression was dragging things down.

- Feature importance: latitude mattered most (0.41), then humidity (0.26), pressure (0.20), longitude (0.10), cloud cover (0.03). Latitude basically stands in for climate zone, so this tracks.

- Anomaly detection: Used z-scores to flag temperature readings more than 3 standard deviations out — catches the extreme heat/cold days in the data.

Air quality: Checked correlations between temperature, humidity, PM2.5, and CO to see how weather and air quality relate.

Spatial/climate patterns: Looked at country-level averages and monthly aggregates to see how temperature varies by region and season.

## Takeaways

Latitude beats every atmospheric variable I tested for predicting temperature — geography just matters more than day-to-day conditions.
A dumb moving average is a genuinely decent baseline here.
Random Forest handling the non-linearity is why it beat both Linear Regression and the ensemble.


###### If I had more time

Test the forecasting on more than one city, or use an actual time-series model like ARIMA/Prophet instead of a moving average.
Data's daily, not hourly, so there's a ceiling on how fine-grained the forecast can get.
Would add real charts for the air quality correlations instead of just a printed matrix.