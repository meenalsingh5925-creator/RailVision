# 🚆 RailVision
### Railway Network Intelligence & Infrastructure Reliability Platform

**Understand Railway Demand. Monitor Infrastructure. Prioritise Improvement.**

RailVision is an end-to-end data analytics and decision-support platform designed to analyse railway passenger demand, evaluate infrastructure reliability, identify stations requiring further review, and support future network planning.

The project combines data engineering, exploratory data analysis, statistical analysis, machine learning, forecasting, interactive dashboards and business intelligence reporting.

---

## 🌐 Live Dashboards

| Platform | Description |
|---|---|
| Streamlit Dashboard | Interactive Python-based railway analytics application |
| Looker Studio Report | Five-page business intelligence and reporting dashboard |
| GitHub Repository | Source code, datasets, scripts and project documentation |

- **Streamlit:** https://railvision-pch7wdfanezqspxzzq4rdq.streamlit.app/
- **Looker Studio:** https://datastudio.google.com/reporting/f00f0b26-fd33-4e7a-be3a-dbb80dcf9d70
- **GitHub:** https://github.com/meenalsingh5925-creator/RailVision

---

## 🎯 Project Objectives

- Analyse historical railway passenger demand.
- Identify geographic and station-level demand patterns.
- Evaluate elevator and escalator availability.
- Develop an explainable station-priority review model.
- Forecast future passenger demand.
- Compare hypothetical demand and capacity scenarios.
- Present analytical findings through interactive dashboards.

---

## 📊 Key Analytical Components

### 1. Ridership Intelligence
- Historical passenger demand analysis.
- Station and borough comparisons.
- Monthly demand trends.
- Identification of high-demand locations.

### 2. Infrastructure Reliability
- Elevator and escalator availability analysis.
- Equipment performance comparisons.
- Station-level infrastructure monitoring.
- Infrastructure data coverage assessment.

### 3. Station Priority Review
- Explainable station-priority scoring.
- Priority category distribution.
- Station ranking and review queue.
- Identification of records requiring additional review.

### 4. Demand Forecasting
- Historical demand modelling.
- Forecast model comparison.
- Seasonal-naive forecasting approach.
- Twelve-month demand projections.

### 5. Capacity Scenario Planning
- Hypothetical demand scenarios.
- Relative pressure sensitivity analysis.
- Comparative planning insights.

---

## 📈 Project Findings

Selected analytical results from the current project:

| Metric | Result |
|---|---:|
| Ridership records | 48,296 |
| Station complexes in ridership dataset | 424 |
| Ridership reporting period | February 2017 – November 2026 |
| Equipment-month records | 85,171 |
| Stations matched for infrastructure analysis | 152 |
| Stations eligible for priority scoring | 127 |
| Elevator weighted availability | 96.43% |
| Escalator weighted availability | 92.90% |
| Forecast backtest WAPE | 3.53% |

**Important:** The forecasting evaluation uses a consistent 192-station historical cohort, not the entire railway network. The priority score is a provisional review-prioritisation tool, not a safety rating or confirmed equipment-failure prediction.

---

## 🖥️ Dashboard Pages

### Streamlit Application

1. Executive Overview
2. Ridership Intelligence
3. Infrastructure Reliability
4. Station Priority Review
5. Forecasting & Planning
6. Data Explorer

### Looker Studio Report

1. Executive Overview
2. Geographic Hotspots
3. Service Performance
4. Priority Review Queue
5. Trends & Planning

---

## 🛠️ Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualisation | Plotly |
| Dashboard Development | Streamlit, Looker Studio |
| Data Processing | Google Colab |
| Version Control | Git, GitHub |
| Forecasting | Statistical forecasting |
| Data Storage | CSV datasets |

---

## 🏗️ Project Architecture

```text
RailVision
    |
    |-- Data Collection
    |
    |-- Data Cleaning & Processing
    |
    |-- Exploratory Data Analysis
    |
    |-- Infrastructure Analysis
    |
    |-- Station Priority Modelling
    |
    |-- Demand Forecasting
    |
    |-- Scenario Analysis
    |
    |-- Streamlit Application
    |
    |-- Looker Studio BI Report
    |
    |-- Documentation & Reporting
```

---

## 📁 Repository Structure

```text
RailVision/
|
|-- data/
|   |-- raw/
|   |-- processed/
|   |-- external/
|
|-- notebooks/
|
|-- scripts/
|
|-- models/
|
|-- reports/
|   |-- quality_report/
|   |-- executive_summary/
|
|-- dashboard/
|
|-- sql/
|
|-- config/
|
|-- app.py
|-- requirements.txt
|-- README.md
```

---

## 🚀 Run the Streamlit Application

Clone the repository:

```bash
git clone https://github.com/meenalsingh5925-creator/RailVision.git
```

Navigate into the project:

```bash
cd RailVision
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app.py
```

---

## 📌 Data & Methodology Notes

- The project uses historical railway-related public datasets.
- Ridership reporting coverage varies across stations and time.
- Infrastructure availability is based on reported equipment records.
- The forecast is limited to its defined historical station cohort.
- Scenario pressure represents a relative sensitivity index, not actual passenger crowding or train capacity utilisation.
- Analytical rankings should support further investigation rather than replace operational engineering judgement.

---

## 👩‍💻 Author

**Meenal Singh**

IIT Madras — BS Data Science and Applications

GitHub: https://github.com/meenalsingh5925-creator

LinkedIn: https://linkedin.com/in/meenal-singh-b49b643a6

---

## ⭐ Project Vision

RailVision aims to demonstrate how data analytics, statistical modelling, forecasting and interactive business intelligence can support better understanding of railway networks and infrastructure planning.

**Understand. Analyse. Predict. Improve.**
