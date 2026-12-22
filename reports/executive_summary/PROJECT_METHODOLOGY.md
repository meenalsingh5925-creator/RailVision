
# RailVision — Project Methodology

## 1. Data Collection
Two public NYC MTA datasets were used:
- Monthly subway station ridership.
- Elevator and escalator availability.

## 2. Data Preparation
- Cleaned and standardised column names and data types.
- Checked missing values, duplicates and invalid records.
- Audited station identifiers before integrating datasets.
- Preserved data-quality issues for transparent reporting.

## 3. Passenger Demand Analysis
- Analysed station-level and borough-level ridership.
- Examined monthly and seasonal trends.
- Created a balanced panel of 192 stations with complete historical coverage.

## 4. Infrastructure Analysis
- Evaluated elevator and escalator availability.
- Examined outage exposure and equipment performance.
- Investigated inconsistencies between availability and outage records.

## 5. Maintenance Review Prioritisation
Created a weighted, explainable score using:
- Availability concern: 40%
- Unscheduled outage exposure: 35%
- Passenger demand: 15%
- Equipment exposure: 10%

Only stations meeting minimum data coverage requirements were scored.

## 6. Demand Forecasting
Compared forecasting methods using rolling one-month-ahead backtesting.

Seasonal naive forecasting was selected based on the lowest WAPE.

## 7. Scenario Planning
Compared hypothetical demand changes of -5%, 0% and +5% with capacity-growth assumptions of 0%, 2% and 5%.

## 8. Visualisation
Looker Studio was used to present network performance, geographic patterns, infrastructure indicators, review priorities and planning scenarios.

## 9. Limitations
The analysis is based on historical data. Scores are not failure predictions, and scenario indicators are not actual capacity utilisation.
