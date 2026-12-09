# 🚲 VELO INTELLIGENCE

## Urban Mobility Intelligence: Understanding and Predicting Bike-Sharing Demand

**Data Analytics | Business Intelligence | Statistical Analysis | Machine Learning**


## Live Application

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://velo-intelligence.streamlit.app/)

**[Explore the Live VELO INTELLIGENCE Dashboard](https://velo-intelligence.streamlit.app/)**

The interactive dashboard is publicly available through Streamlit Community Cloud.
No local installation is required.


---

## 1. Project Overview

VELO INTELLIGENCE is an end-to-end data analytics project exploring historical bike-sharing demand within the Capital Bikeshare system in Washington, D.C.

The project combines data preparation, SQL analysis, exploratory data analysis, statistical analysis, machine learning and interactive dashboard development to investigate rental behaviour and support informed urban mobility decisions.

The analysis covers historical rental data from January 2011 to December 2012.

## 2. Business Objectives

The primary objective is to understand how rental demand varies across different time periods, weather conditions and customer groups.

The project addresses the following business questions:

- When is bike-sharing demand highest and lowest?
- How does demand vary across hours, weekdays, months and seasons?
- What relationships exist between weather conditions and rental demand?
- How do casual and registered riders differ in their usage patterns?
- Can machine learning estimate daily rental demand using historical demand and environmental conditions?
- How can these findings support fleet management and operational planning?

## 3. Dataset

The project uses the Bike Sharing Dataset available through the UCI Machine Learning Repository.

[Original Dataset — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)

**Dataset Attribution:** Fanaee-T, H. (2013). Bike Sharing [Dataset].
UCI Machine Learning Repository.
https://doi.org/10.24432/C5W894

**Dataset Licence:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)


### Supplementary Reference Files

The `season.csv` and `weathersit.csv` files provide supplementary
category definitions based on the UCI Bike Sharing Dataset documentation.

During the data quality audit, the season lookup was corrected to
reflect the official mapping: 1 = Winter, 2 = Spring, 3 = Summer,
and 4 = Fall.

The original rental datasets remain unchanged.


| Dataset | Observations | Columns |
|---|---:|---:|
| Daily rental data | 731 | 16 |
| Hourly rental data | 17,379 | 17 |

**Location:** Washington, D.C., United States

**Period:** January 2011 – December 2012

The datasets include calendar information, weather conditions, environmental measurements, casual rentals, registered rentals and total rental counts.

## 4. Technologies and Tools

| Category | Technologies |
|---|---|
| Programming | Python |
| Database and querying | SQL, MySQL |
| Data manipulation | pandas, NumPy |
| Data visualisation | Matplotlib, Seaborn, Plotly |
| Statistical analysis | SciPy, Pingouin, Statsmodels |
| Machine learning | Scikit-learn |
| Model persistence | Joblib |
| Interactive dashboard | Streamlit |
| Development environment | VS Code, Jupyter Notebook |
| Version control | Git, GitHub |

## 5. Analytical Methodology

The project follows a structured analytical workflow:

1. Data loading and initial inspection
2. Data cleaning and quality validation
3. SQL-based data analysis
4. Exploratory data analysis
5. Statistical analysis
6. Feature engineering
7. Chronological model training and evaluation
8. Baseline forecasting comparison
9. Interactive dashboard development
10. Reproducibility and application testing

Historical demand features were constructed using previous observations to avoid introducing future rental information into the prediction inputs.

## 6. Key Findings

### Rental Demand Overview

| Performance Indicator | Result |
|---|---:|
| Total recorded rentals | 3,292,679 |
| Average daily rentals | 4,504 |
| Highest daily rentals | 8,714 |
| Lowest daily rentals | 22 |

### Seasonal Demand

| Season | Average Daily Rentals |
|---|---:|
| Winter | 2,604 |
| Spring | 4,992 |
| Summer | 5,644 |
| Fall | 4,728 |

Summer recorded the highest average daily demand, while winter recorded the lowest.

June was the highest-demand calendar month, and January was the lowest.

### Weather Impact

| Weather Condition | Average Daily Rentals |
|---|---:|
| Clear / Partly Cloudy | 4,877 |
| Mist / Cloudy | 4,036 |
| Light Rain / Snow | 1,803 |

Historical rental demand was higher during favourable weather conditions and lower during less favourable conditions.

These results demonstrate an association between weather and demand rather than establishing causation.

### Customer Behaviour

Registered riders displayed pronounced morning and evening rental peaks, suggesting commuting-related usage.

Casual riders displayed greater rental activity around midday and afternoon, suggesting more recreational usage.

Individual trip purposes are not directly recorded in the dataset.

## 7. Machine Learning

A Random Forest Regressor was developed to estimate daily bike-sharing demand using calendar features, weather conditions and historical rental demand.

The final model uses 13 input features, including seven-day and fourteen-day historical rolling averages.

A chronological training and test split was used instead of random sampling to preserve the time-dependent structure of the dataset.

Time-series cross-validation was used to compare model configurations and benchmark forecasting performance.

### Time-Series Cross-Validation Results

| Forecasting Method | MAE | RMSE | Mean R² |
|---|---:|---:|---:|
| Random Forest | 896.34 | 1,090.36 | -0.4665 |
| 14-Day Moving Average | 708.48 | 933.03 | 0.0284 |

The fourteen-day moving average achieved approximately 21% lower mean absolute error than the Random Forest and performed better in four of five validation folds.

This demonstrates the importance of comparing machine learning models against simple forecasting baselines before recommending operational adoption.

### Final Random Forest Test Results

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 859.51 |
| Root Mean Squared Error (RMSE) | 1,124.02 |
| R² Score | 0.6432 |

The historical test period was also used during earlier model comparisons. Therefore, these results should be interpreted as exploratory rather than fully independent validation.

The Random Forest model is retained for historical demand scenario exploration, not as the preferred operational forecasting method.

## 8. Interactive Dashboard

The VELO INTELLIGENCE Streamlit dashboard provides six interactive analytical pages:

| Page | Purpose |
|---|---|
| Overview | Project introduction, key performance indicators and rental trends |
| Demand Analysis | Hourly, weekday, monthly and seasonal demand patterns |
| Weather Impact | Relationships between weather conditions and rental demand |
| Usage Patterns | Casual and registered rider behaviour |
| Demand Predictions | Historical machine learning scenario simulator |
| Business Insights | Analytical findings and operational recommendations |

The dashboard includes interactive charts, historical date selection, weather inputs, model performance information and business recommendations.

Dataset and model caching are implemented using Streamlit to avoid unnecessary repeated loading.

### Dashboard Preview

#### Overview — Key Performance Indicators

![VELO INTELLIGENCE Overview](assets/dashboard_overview.png)

*Historical rental performance, project overview and dashboard navigation.*

#### Demand Analysis

![Demand Analysis](assets/demand_analysis.png)

*Exploring historical bike-sharing demand across different time periods.*

#### Model Performance and Validation

![Model Performance](assets/model_performance.png)

*Time-series cross-validation, baseline comparison and model limitations.*

#### Historical Demand Simulator

![Demand Predictions](assets/demand_predictions.png)

*Interactive machine learning scenario simulation with historical demand comparisons.*



## 9. Business Recommendations

### Fleet Management

Use historical demand patterns to inform fleet availability and resource planning during peak rental periods.

### Weather-Based Planning

Consider weather forecasts alongside historical rental patterns when preparing operational resources.

### Customer Engagement

Explore targeted promotions for casual riders while maintaining reliable service during peak demand periods.

### Seasonal Planning

Prepare for increased demand during warmer months and consider scheduling non-urgent maintenance during lower-demand periods.

Station-level data would be required to develop specific bike redistribution and station availability recommendations.

## 10. Project Structure

- `Data/` — Original datasets and supporting data documentation
- `assets/` — Project visual assets
- `bike_sharing_eda.ipynb` — Exploratory analysis, statistical analysis and machine learning
- `bike_sharing_final.sql` — SQL analysis script
- `sql_data_analysis.sql` — Supporting SQL analysis script
- `bike_sharing_model.pkl` — Trained Random Forest model
- `app.py` — Streamlit dashboard application
- `requirements.txt` — Python package dependencies
- `PROJECT_LOG.md` — Development history, technical decisions and audit milestones
- `README.md` — Project documentation

## 11. Installation and Execution

The project was developed and tested using Python 3.12 in a Windows development environment.

From the project root directory, create a virtual environment:

`py -3.12 -m venv .venv`

Install the required dependencies using PowerShell:

`& ".\.venv\Scripts\python.exe" -m pip install -r requirements.txt`

Launch the Streamlit dashboard:

`& ".\.venv\Scripts\python.exe" -m streamlit run app.py`

Open the local application in your browser using the URL displayed in the terminal.

The Jupyter Notebook can also be opened in VS Code using the project virtual environment.

## 12. Project Limitations

- The dataset represents historical conditions from 2011–2012 and may not reflect current urban mobility behaviour.
- The dataset contains aggregated rental counts rather than individual trip or station-level information.
- Observed statistical relationships do not necessarily establish causation.
- The Random Forest model did not outperform the fourteen-day moving average during time-series cross-validation.
- The historical test period is not a fully independent evaluation dataset.
- The prediction simulator uses historical dates, actual previous rental demand and user-selected weather conditions. It is not a live forecasting system.
- Local application functionality has been verified, but cloud deployment and independent predictive validation remain unverified.

## 13. Future Improvements

- Incorporate more recent bike-sharing datasets.
- Introduce station-level and geographical analysis.
- Evaluate alternative forecasting models against established baselines.
- Conduct independent out-of-sample model validation.
- Integrate live weather and rental data.
- Integrate AI-assisted business intelligence using validated analytical        results.
- Develop automated executive summaries and downloadable business reports.
- Introduce natural language Q&A for interactive data exploration.
- Explore AI-generated explanations of demand predictions and operational recommendations.
- Develop operational forecasting capabilities following further validation.

## 14. Project Conclusion

VELO INTELLIGENCE demonstrates how data analytics, statistical analysis, machine learning and interactive visualisation can be combined to investigate real-world business problems.

Beyond identifying historical demand patterns, the project highlights the importance of data quality, model benchmarking, reproducibility and transparent communication of analytical limitations.

The project translates technical findings into practical business insights that could support urban mobility planning and bike-sharing operations.

---

**VELO INTELLIGENCE — Turning Mobility Data into Business Insights**

Independent Data Analytics Portfolio Project