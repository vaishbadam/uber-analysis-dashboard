# Uber Trip Analytics Dashboard

## What this project does
A runnable interactive dashboard for exploring a ride-hailing trip dataset. It shows KPIs, revenue trends, city comparisons, vehicle performance, hourly demand, filters, and a filtered-data download.

**Important:** `uber_trips.csv` is a synthetic learning dataset with 1,000 generated rows. It is not official Uber data, and its fares are illustrative only.

## Tech used
- Python
- Pandas: loading, filtering, grouping and aggregating trip data
- Streamlit: dashboard UI, sidebar filters and KPI cards
- Plotly: interactive charts

## Run it on your computer
1. Install Python 3.10 or later.
2. Extract this project folder.
3. Open a terminal in this folder.
4. Create a virtual environment (recommended):
   - Windows: `py -m venv .venv`
   - Activate: `.venv\\Scripts\\activate`
5. Install packages: `pip install -r requirements.txt`
6. Start the dashboard: `streamlit run app.py`
7. Open the local address Streamlit prints (usually `http://localhost:8501`).

## How it works — step by step
1. `load_data()` reads `uber_trips.csv` into a Pandas DataFrame and parses the timestamp column.
2. Pandas derives `trip_date`, `hour`, `day_name`, and `month` from the timestamp.
3. Sidebar widgets collect selected cities, vehicle types, trip statuses and date range.
4. Boolean filters create `filtered`, the subset currently selected by the user.
5. KPI calculations use the filtered rows. Revenue and average fare are calculated only from completed trips.
6. `groupby()` aggregates data for charts:
   - date → daily revenue
   - city → revenue by city
   - vehicle type → completed trip count
   - hour → trip demand by hour
7. Plotly renders interactive charts.
8. The download button exports the filtered rows as a CSV file.

## Understanding the key calculations
- Completed-trip revenue = sum of `fare_amount` for completed trips.
- Average completed fare = completed-trip revenue / number of completed trips.
- Cancellation rate = cancelled trips / all trips in the current selection × 100.
- Average distance = mean distance of completed trips.

## Suggested exercises
1. Add a chart for payment type.
2. Compare average trip duration by vehicle type.
3. Add a weekday/weekend filter.
4. Add a top-5 city ranking.
5. Import the CSV into Power BI and recreate the charts using `powerbi_dax_measures.txt`.

## Power BI version
The CSV and DAX measures are included so you can recreate the analysis in Power BI Desktop. Import the CSV, set `trip_datetime` to Date/Time, create the measures, and add cards, line charts, bar charts and slicers. This folder does not contain a `.pbix` file.

## Interview explanation
"I built a trip analytics dashboard using Python, Pandas, Streamlit and Plotly. I loaded and transformed trip timestamps, created filters for city, vehicle type, status and date, calculated KPIs such as completed-trip revenue and cancellation rate, and visualized trends by date, city, vehicle type and hour. The dashboard also exports the filtered data."
