# 🌤️ Weather Analytics Projects

**Project collection | Python · Data Analytics · API Integration · Reporting Automation**

Two standalone portfolio projects use weather data to demonstrate distinct skills: historical statistical analysis in Melbourne and API-driven forecast reporting in Malaysia. Each has its own notebook, methodology and documentation.

## 🗂️ Explore the Projects

| Project | Focus | Notebook |
| :--- | :--- | :--- |
| [🌏 Melbourne Historical Weather Analytics](./Melbourne/README.md) | Historical temperature analysis, descriptive statistics, moving averages and seasonality | [WeatherAnalysis.ipynb](./Melbourne/WeatherAnalysis.ipynb) |
| [🇲🇾 Malaysia Weather Intelligence Pipeline](./METMalaysia/README.md) | Authenticated API ingestion, pagination, data validation, geographic mapping, CSV/charts/PDF reports and optional SMTP delivery | [METMalaysia_Weather.ipynb](./METMalaysia/METMalaysia_Weather.ipynb) |

## 🧠 Skills Demonstrated

- **Data analytics:** Cleaning, descriptive statistics, time-series trends, and visualisation
- **Data engineering fundamentals:** API requests, JSON processing, pagination, rate-limit handling, and data-quality checks
- **Reporting automation:** Reproducible outputs, PDF reporting and optional email delivery
- **Analytical judgement:** Validating assumptions, reporting missing geographic mappings and documenting limitations

## 📁 Supporting Files

Each notebook and its dedicated README are located in the corresponding `Melbourne/` or `METMalaysia/` subfolder. Shared setup files remain in this parent folder.

- [EMAIL_SETUP_GUIDE.md](./EMAIL_SETUP_GUIDE.md) — Optional email configuration
- [requirements.txt](./requirements.txt) — Python dependencies
- Project-specific images and outputs are organised within the respective project folders

**Scope:** The Melbourne project analyses historical temperatures. The METMalaysia project analyses published forecasts; it does not independently predict weather. Email delivery is optional and unattended scheduling has not yet been implemented.

## 🚧 Potential Enhancements

Improve clean-run reproducibility, implement scheduling, strengthen data freshness checks and explore an interactive weather explorer. These are future improvements, not completed features.

[← Back to the main portfolio](../README.md)
