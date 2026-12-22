
# RAILVISION — Executive Summary

## Project Overview
RailVision is a railway network intelligence and infrastructure reliability analytics platform using NYC MTA subway data.

## 1. Passenger Demand
- Analysed 48,296 station-month records.
- Covered 424 station complexes across four boroughs.
- Created a consistent cohort of 192 stations with complete monthly histories.

## 2. Infrastructure Reliability
- Analysed 85,171 elevator and escalator records.
- Evaluated equipment availability, outages and data consistency.
- Identified records requiring additional data-quality review.

## 3. Maintenance Review Prioritisation
- Evaluated 152 matched stations.
- 127 stations met the minimum data coverage requirements.
- Created an explainable weighted review-priority scoring framework.
- Identified 19 very-high-priority and 48 high-priority stations.

## 4. Demand Forecasting
- Compared multiple forecasting approaches using rolling one-month-ahead backtesting.
- Selected seasonal naive forecasting based on the lowest WAPE of 3.53%.
- Produced a 12-month forecast for the consistent 192-station cohort.

## 5. Scenario Planning
- Developed low, baseline and high demand scenarios.
- Evaluated hypothetical capacity growth scenarios of 0%, 2% and 5%.
- Created a relative pressure indicator for planning comparisons.

## Technology
Python, Pandas, NumPy, Scikit-learn, SQL, Looker Studio and GitHub.

## Important Limitations
- The maintenance score is a review-prioritisation tool, not a failure prediction.
- Forecasts apply to the consistent 192-station cohort, not the entire network.
- Scenario pressure is not actual train capacity utilisation.
- Historical associations do not establish causation.

## Outcome
RailVision demonstrates an end-to-end railway analytics workflow combining passenger demand, infrastructure data quality, reliability analysis, maintenance review prioritisation and forecasting.
