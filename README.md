# 🚀 Dalia's Data Science & Analytics Portfolio

Hey there! 👋 Welcome to my personal data science portfolio. I'm **Nurul Dalia**, from Malaysia, a Data Analyst and Digital Operations professional who loves bridging the gap between raw, messy data and practical, automated solutions.

This portfolio brings together my work in data analysis, machine learning, data visualisation, and workflow automation. Through Python notebooks, an interactive data application, and business intelligence reporting, I explore how data can support practical operational decisions. When I'm not writing pipelines or analysing datasets, you'll usually find me reading non-fiction books, exploring scholarly articles, or listening to podcasts.

---

## 📂 Featured Projects

| Project Folder | Core Focus & Tech Stack | Description |
| :--- | :--- | :--- |
| **[🇦🇺 Melbourne Historical Weather Analytics](./01_weather_pipeline/Melbourne)** | Python, Pandas, NumPy, Matplotlib, Seaborn | Historical daily minimum temperature analysis across 3,650 observations (1981–1990), calendar completeness, descriptive statistics and moving averages. |
| **[🇲🇾 Malaysia Weather Intelligence Pipeline](./01_weather_pipeline/METMalaysia)** | Python, Pandas, REST API, JSON, SMTP | Authenticated forecast ingestion, pagination, validation, geographic mapping and automated CSV, chart and PDF reporting. Analysed 12,390 forecast records across 2,065 locations in the documented snapshot. |
| **[02_machine_learning](./02_machine_learning)** | Scikit-Learn, Pandas, Seaborn | **🤖 Predictive & Unsupervised ML:** Explores supervised linear regression and unsupervised K-Means clustering, including model evaluation and interpretation. |
| **[03_visualisation](./03_visualisation)** | Power BI, DAX, Data Modelling, Data Visualisation | **🚚 FlowTrade Logistics:** An interactive, four-page freight-forwarding BI and risk analytics report covering delivery performance, delays, profitability, risk screening and exception monitoring. |
| **[data-flow-hub](./data-flow-hub)** | Python, Flask, Pandas, SQLite, React, Vite, Tailwind CSS | **🧹 DataFlow Hub:** A local portfolio application for configurable data preparation, quality review, SQL exploration, insights, processing history and downloadable audit evidence. Core implementation documented; final functional verification pending. |

---

## 🌤️ Weather Analytics — Independent Projects

**Melbourne:** Historical observation analysis with two missing calendar dates identified, mean daily minimum temperature of 11.18°C and 7-day/30-day moving averages. [Explore Melbourne](./01_weather_pipeline/Melbourne).

**Malaysia:** API-based forecast reporting with complete expected datatype coverage and 95.88% geographic mapping coverage in the 19 October 2026 snapshot. Unresolved locations are explicitly retained. [Explore Malaysia](./01_weather_pipeline/METMalaysia).

The Melbourne analysis is descriptive; the Malaysia pipeline processes published forecasts rather than independently predicting weather.

---

## 🚚 Featured Visualisation: FlowTrade Logistics

**FlowTrade Logistics** is an independent, logistics-inspired Power BI portfolio project built with **synthetic data**. It demonstrates how shipment, carrier, delay, and financial information can be modelled into a report that supports operational and commercial decision-making.

The report contains four pages:

1. **Executive Overview** — Shipment status, on-time delivery rate, delay incidence, revenue, profit, and carrier revenue contribution.
2. **Operational Performance** — On-time versus late deliveries, recorded delay incidence by mode and carrier, and delay hours per shipment.
3. **Freight Financial Performance** — Revenue-to-profit waterfall, carrier financial matrix, profit margin comparisons, and revenue-versus-margin analysis.
4. **Risk Assessment** — Rule-based carrier screening, flagged shipment register, revenue concentration and recommended review actions.

### 📊 Dataset and headline metrics

The synthetic dataset includes **600 shipments** across **Air, Road, and Sea** transport modes and **six carriers**.

| Metric | Result |
| :--- | ---: |
| Total Shipments | 600 |
| Delivered Shipments | 477 |
| On-Time Delivery Rate | 82.81% |
| Recorded Delay Incidence Rate | 15.17% |
| Freight Revenue | $931,991.42 |
| Freight Profit | $229,600.77 |
| Freight Profit Margin | 24.64% |
| Flagged Shipments | 124 |
| Flagged Shipment Rate | 20.67% |
| Flagged Revenue | $197,902.03 |

Risk screening uses illustrative thresholds; flagged revenue is associated exposure, not actual loss.

**Definitions matter:** On-time delivery rate is calculated from delivered shipments, while recorded delay incidence measures shipments with a recorded delay event out of all shipments. These are distinct operational indicators.

### 🧭 Interactive reporting features

- Synchronized **Carrier** and **Transport Mode** slicers on the original three pages
- Page navigation and **Reset Filters** controls
- Cross-filtering between visuals
- Transport-mode-to-carrier drill-down
- Carrier-level drillthrough to financial performance
- Conditional formatting for comparative profit margins
- Consistent earthy dashboard styling 🌿

Explore the full project documentation: **[FlowTrade Logistic](./03_visualisation/FlowTrade%20Logistic)**.

---

## 🛠️ Global Tech Stack

- **Languages:** Python, SQL, DAX
- **Data & Analytics:** Pandas, NumPy, Advanced Excel (Power Query), Power BI
- **Machine Learning & Statistics:** Scikit-Learn, Seaborn, Matplotlib, Statistical Profiling
- **Applications & Automation:** Flask, SQLite, React, Vite, Tailwind CSS, SMTP
- **Workflow:** Git, GitHub, Jupyter Notebooks

---

## 🧭 Exploring This Repository

Start with each project's folder and README for its purpose, files, methodology, and setup instructions. The analysis projects use Jupyter notebooks; DataFlow Hub has separate Python and Node.js requirements. The FlowTrade Logistics visualisation was developed in Power BI Desktop.

The datasets and portfolio examples are intended for learning and demonstration. **FlowTrade Logistics uses synthetic data, not confidential employer or customer records.**

---

## 📫 Let's Connect

- **LinkedIn:** [Nurul Dalia Zulkifli](https://www.linkedin.com/in/nurul-dalia-zulkifli)
- **Email:** nurulzkf@gmail.com
