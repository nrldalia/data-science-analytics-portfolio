# 🌏 Melbourne Historical Weather Analytics

**Python · Statistical Analysis · Time-Series Analysis · Data Quality**

## 📌 Overview

**Notebook:** [WeatherAnalysis.ipynb](./WeatherAnalysis.ipynb)


The original workflow analyses historical daily minimum temperatures in Melbourne, Australia, from 1981 to 1990.

**Dataset:** Public Daily Minimum Temperatures dataset, available from the [Brownlee Datasets repository](https://github.com/jbrownlee/Datasets).

## 🎯 Business and analytical questions

- What is a typical daily minimum temperature, and how variable is it?
- How do seasonal patterns differ from short-term fluctuations?
- How can missing calendar dates affect rolling statistics?
- How can a repeatable reporting workflow communicate historical observations?

## 📊 Results from the saved notebook

| Metric | Result |
|---|---:|
| Valid daily observations | 3,650 |
| Expected calendar days | 3,652 |
| Missing calendar dates | 2 |
| Duplicate dates | 0 |
| Invalid temperature records | 0 |
| Mean daily minimum | 11.18 °C |
| Median | 11.00 °C |
| Standard deviation | 4.07 °C |
| Skewness | 0.17 |
| Observed range | 0.00–26.30 °C |

The missing dates are 31 December 1984 and 31 December 1988. They are distinct from missing values within existing records. The workflow preserves calendar gaps without inventing temperatures. The mean and median are close, and skewness indicates an approximately symmetric distribution.

## 🔍 Analytical Workflow

1. Import and validate the historical dataset.
2. Inspect missing values, duplicate dates, and invalid records.
3. Calculate descriptive temperature statistics.
4. Visualise temperature distributions and daily trends.
5. Calculate 7-day and 30-day moving averages.
6. Investigate monthly seasonality and annual summaries.
7. Generate reusable analytical outputs.
8. Optionally deliver reports through Gmail SMTP.

Moving averages are used for descriptive smoothing, not as a predictive weather model.

## 📁 Original Workflow Outputs

The notebook can generate:

- `cleaned_weather.csv`
- `temperature_distribution.png`
- `temperature_boxplot.png`
- `daily_temperature_trend.png`
- `moving_averages.png`
- `monthly_seasonality.png`
- `annual_temperature_summary.csv`
- `weather_summary_report.txt`

For email configuration, see [EMAIL_SETUP_GUIDE.md](../EMAIL_SETUP_GUIDE.md).

---


## ▶️ Reproduce the analysis

Open the linked notebook in Jupyter or Google Colab, install the required libraries using the [shared requirements](../requirements.txt), and run the cells in order. Inspect the data-quality checks before interpreting statistics and generated charts. Email delivery is optional and requires private credentials.

## 🧠 Skills demonstrated

Time-series preparation, calendar completeness checks, descriptive statistics, exploratory visualisation, rolling-window analysis and reproducible reporting.

## 🛠️ Technologies
Python, pandas, NumPy, Matplotlib, seaborn, and Google Colab / Jupyter Notebook.

**Note:** The analysis is descriptive; moving averages smooth historical temperature data and are not forecasts.

[← Back to Weather Analytics Projects](../README.md)
