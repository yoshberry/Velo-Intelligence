# VELO INTELLIGENCE — Project Log

**Project:** Urban Mobility Intelligence: Understanding and Predicting Bike-Sharing Demand  
**Status:** Streamlit dashboard operational; prediction system upgraded to date-specific historical scenarios.

## 1. Project environment

- Platform: Windows
- IDE: VS Code
- Language: Python
- Environment: `.venv`
- Dashboard: Streamlit
- Data analysis: Pandas, NumPy, Matplotlib, Seaborn, Plotly
- Machine learning: Scikit-learn
- Model persistence: Joblib

## 2. Project files

- `app.py` — Streamlit dashboard
- `bike_sharing_eda.ipynb` — Exploratory analysis and machine learning
- `bike_sharing_final.sql`
- `sql_data_analysis.sql`
- `bike_sharing_model.pkl` — Saved Random Forest model
- `Data/day.csv`
- `Data/hour.csv`
- `Data/Readme.txt`
- `Data/season.csv`
- `Data/weathersit.csv`

## 3. Dataset

Washington, D.C. bike-sharing data, 2011–2012.

- Daily dataset: 731 observations
- Hourly dataset: 17,379 observations
- Daily date range: 2011-01-01 to 2012-12-31

## 4. Data preparation and feature engineering

Daily dataset sorted chronologically:

`day.sort_values('dteday').reset_index(drop=True)`

Original features:
- season
- yr
- mnth
- holiday
- weekday
- workingday
- weathersit
- temp
- atemp
- hum
- windspeed

Historical features:
- cnt_lag_1
- cnt_lag_7
- rolling_mean_7
- rolling_mean_14

Rolling averages use `.shift(1)` to exclude current-day demand.

`day_model` removes rows with missing values in the four historical features.

Result: 717 observations.

## 5. Final machine learning model

Algorithm: RandomForestRegressor

Parameters:
- n_estimators=100
- random_state=42

Final model variable: `final_rf_model`

Final features:
- 11 original features
- rolling_mean_7
- rolling_mean_14

Total: 13 features.

Chronological train-test split:
- Training: 573 observations
- Testing: 144 observations
- Training period: 2011-01-15 to 2012-08-09
- Testing period: 2012-08-10 to 2012-12-31
- test_size=0.2
- shuffle=False

Final test performance:
- MAE: 859.51
- RMSE: 1124.02
- R²: 0.6432

Saved model:
`bike_sharing_model.pkl`

## 6. Important modelling distinction

An earlier five-fold TimeSeriesSplit experiment used `features_no_rolling`. It must not be presented as validation of the final 13-feature model.

The final model's cross-validation performance still needs to be evaluated separately.

The existing test evaluation uses historical rolling features constructed from actual preceding demand observations. This represents a one-day-ahead prediction scenario, not an unrestricted multi-day forecast.

## 7. Streamlit dashboard

Pages:
- Overview
- Demand Analysis
- Weather Impact
- Usage Patterns
- Demand Predictions
- Business Insights

Dashboard styling:
- Dark charcoal and navy theme
- Forest green and lime accents
- Premium KPI cards
- Plotly charts

## 8. Recent improvements to Demand Predictions

Completed:
- Converted daily and hourly date columns to datetime.
- Sorted both datasets chronologically.
- Replaced manual calendar selectors with a date picker.
- Automatically retrieves season, year, month, holiday, weekday and workingday from the selected historical date.
- Calculates 7-day and 14-day averages using observations strictly before the selected date.
- Preserved the original 13 model features.

Testing completed:
- 15 January 2011: prediction 2,218; 7-day average 1,193; 14-day average 1,269.
- 16 January 2011: prediction 2,245; 7-day average 1,235; 14-day average 1,288.
- 15 January 2012: prediction 4,399; 7-day average 3,054; 14-day average 3,009.

The date-specific calculations and dashboard output are working.

## 9. Outstanding tasks

1. Confirm sorting occurs before lag and rolling feature calculations.
2. Audit the final model's feature preparation and evaluation for leakage.
3. Evaluate the final 13-feature model using chronological cross-validation.
4. Review the prediction system's historical scenario limitations.
5. Improve prediction input validation and user explanations.
6. Review dashboard consistency, code quality and performance.
7. Prepare professional README and GitHub documentation.
8. Complete deployment checks.

## 10. Working preferences

- Work step by step.
- Make one code change at a time.
- Always identify the exact file and code location.
- Provide the exact search phrase to use with Ctrl+F.
- Explain whether to add, replace or remove code.
- Wait for confirmation before moving to the next change.
- Preserve working functionality.
- Explain technical decisions and their business relevance.
- Distinguish verified results from assumptions and recommendations.

**Documentation rule:** Update this project log whenever significant code, modelling, dashboard, testing or deployment changes are made.


## Project Milestone — 08-12-2026

### Data Quality and Feature Engineering Audit

**Status:** Completed

**File reviewed:** `bike_sharing_eda.ipynb`

### Seasonal Analysis Validation

Confirmed the following season mapping, consistent with the dataset's calendar patterns:

- 1 — Winter
- 2 — Spring
- 3 — Summer
- 4 — Fall

Verified average daily bike rentals:

| Season | Average daily rentals |
|---|---:|
| Winter | 2,604.13 |
| Spring | 4,992.33 |
| Summer | 5,644.30 |
| Fall | 4,728.16 |

Summer recorded the highest average daily demand, approximately 116.74% higher than winter.

The separate season.csv lookup contains inconsistent labels and is not being used as the authoritative mapping.

### Chronological Data Validation

- Total daily observations: 731
- Chronological order: True
- Duplicate dates: 0
- Missing dates: 0

### Historical Feature Validation

Verified the expected missing-value counts:

- Original demand: 0
- cnt_lag_1: 1
- cnt_lag_7: 7
- rolling_mean_7: 7
- rolling_mean_14: 14

Independently verified both rolling averages for 15-01-2011:

- 7-day rolling average: 1193.4285714285713
- 14-day rolling average: 1269.0714285714287
- Both numerical verification checks returned True.

The rolling calculations use shift(1) to exclude the target day's actual demand.

### Final Model Feature Configuration

Confirmed 13 selected input features:

- Calendar: season, yr, mnth, holiday, weekday, workingday
- Weather: weathersit, temp, atemp, hum, windspeed
- Historical demand: rolling_mean_7, rolling_mean_14

The target variable is cnt.

Same-day demand components, casual and registered, are excluded from the final feature configuration.

### Issue Identified and Resolved

A TypeError occurred during independent numerical verification because the dteday column contained strings instead of Pandas datetime values.

The existing datetime conversion cell was executed again, restoring the datetime64[us] data type.

Numerical verification subsequently passed.

The exact execution sequence responsible for the issue has not been established. A fresh-kernel, top-to-bottom notebook execution test remains necessary.

### Outstanding Tasks

- Audit model selection methodology.
- Investigate potential test-set contamination during feature and model selection.
- Verify chronological training and testing boundaries.
- Review time-series cross-validation.
- Establish an appropriate final model evaluation.
- Verify consistency between the notebook, saved model and Streamlit dashboard.
- Complete notebook reproducibility testing.

**Next step:** Model selection and data leakage audit.


## Audit Milestone — Model Selection and Data Leakage

**Date:** 08-12-2026  
**Status:** Completed

### Validation Checks

- Verified chronological separation between 573 training observations and 144 testing observations.
- Confirmed zero overlapping observations.
- Verified all five time-series cross-validation folds.
- Confirmed that the reserved test period was excluded from cross-validation.
- Identified previous reuse of the test period during exploratory model comparisons and feature ablation.

### Forecasting Benchmark Results

| Method | Mean MAE | Mean RMSE | Mean R² |
|---|---:|---:|---:|
| 14-Day Moving Average | 708.48 | 933.03 | 0.0284 |
| 7-Day Moving Average | 712.11 | 941.47 | 0.0091 |
| Naive Forecast | 737.34 | 1,029.53 | -0.1611 |
| Random Forest with Rolling Averages | 896.34 | 1,090.36 | -0.4665 |
| Seasonal Naive Forecast | 931.14 | 1,265.31 | -0.7981 |

### Key Findings

- Random Forest with rolling averages remains the strongest of the three Random Forest configurations compared through time-series cross-validation.
- The 14-day moving average achieved the strongest overall validation performance among the methods in the baseline comparison.
- The 14-day moving average reduced mean MAE by approximately 20.96% compared with Random Forest.
- The baseline outperformed Random Forest in four of the five validation folds.
- Random Forest underestimated demand on average in four of the five folds.
- Demand distribution shifts and limited extrapolation ability were identified as contributing factors to model underperformance.

### Final Methodological Decisions

- Retain the existing Random Forest model for experimental analysis and historical scenario simulation.
- Establish the 14-day moving average as the primary forecasting benchmark.
- Report existing test-period metrics as exploratory historical performance rather than independent generalisation performance.
- Require genuinely unseen chronological data before recommending production deployment.
- Preserve the existing saved model and Streamlit functionality during the audit.

### Documentation Updated

- Cross-Validation Summary and Model Selection
- Prediction Error Analysis Across Validation Periods
- Final Model Evaluation
- Final Modelling Conclusions

### Outstanding Technical Checks

- Resolve the potential execution-order issue involving `final_features`.
- Verify notebook reproducibility from a fresh kernel.
- Protect the existing saved model before executing the complete notebook.
- Verify consistency between notebook findings and Streamlit dashboard claims.




## Step 7 — Streamlit Dashboard and Model Integration Audit

**Date:** 8 December 2026  
**Status:** Completed

### Completed Improvements

- Implemented dataset and model caching using Streamlit.
- Corrected chronological sorting of hourly rental records.
- Standardised seasonal labels across the dashboard.
- Improved the Overview page introduction and historical context.
- Verified descriptive charts and KPI calculations.
- Added model validation results and forecasting limitations.
- Documented the performance advantage of the 14-day moving average baseline.
- Improved weather condition selection and excluded unsupported daily weather categories.
- Clarified normalised weather inputs.
- Refined customer behaviour insights and operational recommendations to reflect the available evidence.
- Successfully restarted and tested all six Streamlit dashboard pages.

### Prediction Functionality Verification

| Historical Date | Predicted Rentals | 7-Day Average | 14-Day Average |
|---|---:|---:|---:|
| 15 January 2011 | 2,218 | 1,193 | 1,269 |
| 16 January 2011 | 2,245 | 1,235 | 1,288 |
| 15 January 2012 | 4,399 | 3,054 | 3,009 |

All three tested scenarios reproduced the expected results.

### Audit Conclusion

The dashboard is functioning successfully in the local development environment. The existing trained model remains unchanged and is presented as a historical demand scenario simulator rather than a live forecasting system.

The application communicates its analytical findings, model performance and data limitations transparently.

Local functionality has been verified. Cloud deployment and independent predictive validation remain unverified.

**Overall audit progress: 7/9 stages completed (77.8%).**


## Step 8 — README and Professional Portfolio Documentation

**Date:** 8 December 2026  
**Status:** Completed

### Completed Improvements

- Created a comprehensive project README.
- Documented the business objectives, dataset, analytical methodology and technologies.
- Presented key analytical findings and business recommendations.
- Documented machine learning performance, baseline comparisons and model limitations.
- Added dashboard screenshots.
- Included installation and execution instructions.
- Documented project limitations and future development opportunities.

### Audit Conclusion

The project documentation provides a structured and transparent overview of the analytical workflow, technical implementation and business value of VELO INTELLIGENCE.

---

## Step 9 — GitHub Readiness and Repository Release

**Date:** 9 December 2026  
**Status:** Completed — local audit and private repository upload

### Completed Improvements

- Created and verified the `.gitignore` configuration.
- Excluded the virtual environment, temporary files and local credential files.
- Added the original dataset attribution and CC BY 4.0 licence information.
- Completed a preliminary credential keyword scan with no matches.
- Reviewed and staged all 19 intended project files.
- Created the initial Git commit.
- Connected the local repository to GitHub.
- Successfully pushed the project to the main branch.
- Verified the repository contents, README, dashboard screenshots and notebook accessibility.

### GitHub Repository

https://github.com/yoshberry/Velo-Intelligence

### Outstanding Release Tasks

- Confirm the provenance of the additional dataset lookup files before public publication.
- Publish the GitHub repository publicly.
- Deploy the Streamlit application to the cloud.
- Verify cloud functionality and reproducibility.
- Add the live dashboard URL to the README.

### Final Audit Conclusion

All nine core project audit stages have been completed. The project has been tested locally, documented and successfully uploaded to GitHub.

Public publication and cloud deployment remain outstanding.

**Overall core audit progress: 9/9 stages completed (100%).**

---

## Final Milestone — Public Release and Cloud Deployment

**Date:** 9 December 2026
**Status:** Completed

### Completed Release Activities

- Corrected the supplementary season lookup and documented dataset attribution.
- Published the GitHub repository publicly.
- Retained the original vertical navigation and dashboard design.
- Successfully deployed the application to Streamlit Community Cloud.
- Verified the functionality of all six dashboard pages online.
- Confirmed that the demand prediction simulator works in the cloud environment.
- Added the live application link to the README.
- Documented future AI-assisted business intelligence and automated reporting opportunities.

### Project Links

- **GitHub Repository:** https://github.com/yoshberry/Velo-Intelligence
- **Live Dashboard:** https://velo-intelligence.streamlit.app/

### Future Development — VELO INTELLIGENCE 2.0

- AI-assisted business intelligence.
- Automated executive summaries and downloadable reports.
- Natural language data exploration.
- AI-generated explanations of analytical findings.
- Improved demand forecasting and independent model validation.
- Integration of more recent and station-level mobility data.

### Final Project Conclusion

VELO INTELLIGENCE has progressed from an exploratory data analytics
project into a publicly accessible professional portfolio application,
combining data analytics, SQL, statistical analysis, machine learning,
business intelligence and interactive data visualisation.

The current application is a historical analytical and demand simulation
tool, not a validated live operational forecasting system.

All nine core audit stages and cloud deployment activities have been
completed. Future AI integration remains a planned extension.

**Core Project Audit: 9/9 — 100% Completed**

**Public Release: Completed**

**Cloud Deployment: Completed**

**Project Status: Version 1.0 Completed**

---

*VELO INTELLIGENCE — Turning Urban Mobility Data into Business Intelligence.*
