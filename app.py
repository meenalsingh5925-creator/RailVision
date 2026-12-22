from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"

st.set_page_config(
    page_title="RailVision | Railway Intelligence",
    page_icon="🚆",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {background:#0B1426;color:#F8FAFC;}
[data-testid="stSidebar"] {background:#101B33;}
h1,h2,h3 {color:#F8FAFC;}
.metric-card {
    background:#17243A;
    border:1px solid #263957;
    padding:18px;
    border-radius:12px;
}
div[data-testid="stMetric"] {
    background:#17243A;
    padding:16px;
    border:1px solid #263957;
    border-radius:12px;
}
</style>
""", unsafe_allow_html=True)

# ---------- DATA HELPERS ----------
@st.cache_data
def load_csv(filename):
    path = DATA / filename
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()

def find_col(df, candidates):
    if df.empty:
        return None
    cols = {str(c).lower().replace(" ", "_"): c for c in df.columns}
    for candidate in candidates:
        key = candidate.lower().replace(" ", "_")
        if key in cols:
            return cols[key]
    for candidate in candidates:
        for key, original in cols.items():
            if candidate.lower().replace(" ", "_") in key:
                return original
    return None

def metric_value(df, candidates, operation="sum"):
    col = find_col(df, candidates)
    if col is None:
        return None
    values = pd.to_numeric(df[col], errors="coerce").dropna()
    if values.empty:
        return None
    if operation == "sum":
        return values.sum()
    if operation == "mean":
        return values.mean()
    if operation == "nunique":
        return df[col].nunique()
    return None

def show_metric(label, value, fmt=None):
    if value is None:
        st.metric(label, "Not available")
    elif fmt == "millions":
        st.metric(label, f"{value / 1_000_000:,.2f}M")
    elif fmt == "percent":
        st.metric(label, f"{value:,.2f}%")
    elif fmt == "integer":
        st.metric(label, f"{value:,.0f}")
    else:
        st.metric(label, f"{value:,.2f}")

# ---------- LOAD DATA ----------
ridership = load_csv("railvision_ridership_cleaned.csv")
priority = load_csv("railvision_final_station_priority_model.csv")
forecast = load_csv("railvision_12_month_demand_forecast.csv")
equipment = load_csv("equipment_type_performance.csv")
infrastructure = load_csv("station_infrastructure_performance.csv")
scenarios = load_csv("railvision_capacity_scenario_summary.csv")

# ---------- SIDEBAR ----------
st.sidebar.title("🚆 RAILVISION")
st.sidebar.caption("Railway Network Intelligence Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Ridership & Demand",
        "Infrastructure Reliability",
        "Station Priority Review",
        "Forecasting & Planning"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Data: NYC MTA public datasets")
st.sidebar.caption("Analytical review platform — not a real-time control system.")

# ---------- HEADER ----------
st.title("RAILVISION")
st.markdown("### Railway Network Intelligence & Infrastructure Reliability")
st.caption("Ridership analytics • Asset availability • Maintenance review • Demand forecasting")
st.divider()

# ---------- PAGE 1 ----------
if page == "Executive Overview":
    st.subheader("Network Executive Overview")

    station_col = find_col(ridership, ["station_complex_id"])
    ridership_col = find_col(ridership, ["ridership"])
    date_col = find_col(ridership, ["month"])

    total_ridership = metric_value(ridership, ["ridership"])
    station_count = metric_value(ridership, ["station_complex_id"], "nunique")
    months = ridership[date_col].nunique() if date_col else None
    priority_count = len(priority) if not priority.empty else None

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        show_metric("Total recorded ridership", total_ridership, "integer")
    with c2:
        show_metric("Station complexes", station_count, "integer")
    with c3:
        show_metric("Reporting months", months, "integer")
    with c4:
        show_metric("Scored priority stations", priority_count, "integer")

    st.markdown("#### Project scope")
    st.write(
        "RailVision combines NYC subway ridership and elevator/escalator "
        "availability data to support network analysis, infrastructure "
        "monitoring, station review prioritisation and demand planning."
    )

    if not ridership.empty and date_col and ridership_col:
        temp = ridership.copy()
        temp[date_col] = pd.to_datetime(temp[date_col], errors="coerce")
        temp[ridership_col] = pd.to_numeric(temp[ridership_col], errors="coerce")
        trend = temp.dropna(subset=[date_col, ridership_col]).groupby(date_col, as_index=False)[ridership_col].sum()
        fig = px.line(
            trend, x=date_col, y=ridership_col,
            title="Monthly Network Ridership",
            template="plotly_dark"
        )
        fig.update_layout(paper_bgcolor="#17243A", plot_bgcolor="#17243A")
        st.plotly_chart(fig, use_container_width=True)

    st.info(
        "Coverage and reporting availability vary over time. Changes in "
        "network totals should be interpreted alongside station coverage."
    )

# ---------- PAGE 2 ----------
elif page == "Ridership & Demand":
    st.subheader("Ridership & Demand Analytics")

    if ridership.empty:
        st.warning("Ridership dataset was not found.")
    else:
        station_col = find_col(ridership, ["station_complex"])
        borough_col = find_col(ridership, ["borough"])
        ridership_col = find_col(ridership, ["ridership"])
        date_col = find_col(ridership, ["month"])

        if borough_col and ridership_col:
            borough_data = ridership.copy()
            borough_data[ridership_col] = pd.to_numeric(borough_data[ridership_col], errors="coerce")
            borough_data = borough_data.groupby(borough_col, as_index=False)[ridership_col].sum()
            fig = px.bar(
                borough_data, x=borough_col, y=ridership_col,
                title="Ridership by Borough",
                template="plotly_dark"
            )
            fig.update_layout(paper_bgcolor="#17243A", plot_bgcolor="#17243A")
            st.plotly_chart(fig, use_container_width=True)

        if station_col and ridership_col:
            top = ridership.copy()
            top[ridership_col] = pd.to_numeric(top[ridership_col], errors="coerce")
            top = top.groupby(station_col, as_index=False)[ridership_col].sum()
            top = top.nlargest(10, ridership_col)
            fig = px.bar(
                top.sort_values(ridership_col), x=ridership_col, y=station_col,
                orientation="h", title="Top 10 Stations by Recorded Ridership",
                template="plotly_dark"
            )
            fig.update_layout(paper_bgcolor="#17243A", plot_bgcolor="#17243A")
            st.plotly_chart(fig, use_container_width=True)

        if date_col and ridership_col:
            temp = ridership.copy()
            temp[date_col] = pd.to_datetime(temp[date_col], errors="coerce")
            temp[ridership_col] = pd.to_numeric(temp[ridership_col], errors="coerce")
            monthly = temp.dropna(subset=[date_col]).groupby(date_col, as_index=False)[ridership_col].sum()
            fig = px.line(
                monthly, x=date_col, y=ridership_col,
                title="Monthly Ridership Trend", template="plotly_dark"
            )
            fig.update_layout(paper_bgcolor="#17243A", plot_bgcolor="#17243A")
            st.plotly_chart(fig, use_container_width=True)

        with st.expander("View ridership dataset"):
            st.dataframe(ridership.head(500), use_container_width=True)

# ---------- PAGE 3 ----------
elif page == "Infrastructure Reliability":
    st.subheader("Infrastructure Reliability")

    if not equipment.empty:
        st.markdown("#### Equipment-type performance")
        st.dataframe(equipment, use_container_width=True)
    else:
        st.warning("Equipment performance dataset was not found.")

    if not infrastructure.empty:
        st.markdown("#### Station infrastructure performance")
        st.dataframe(infrastructure.head(300), use_container_width=True)
    else:
        st.info("Station-level infrastructure performance file was not found.")

    st.caption(
        "Availability and outage measures are based on published MTA equipment "
        "records. Missing values and flagged anomalies should be reviewed before "
        "operational decisions."
    )

# ---------- PAGE 4 ----------
elif page == "Station Priority Review":
    st.subheader("Station Maintenance Review Priorities")

    if priority.empty:
        st.warning("Station priority dataset was not found.")
    else:
        score_col = find_col(priority, ["priority_score"])
        station_col = find_col(priority, ["station_complex", "station_name"])
        category_col = find_col(priority, ["priority_category", "priority_level", "priority_band"])

        if category_col:
            st.markdown("#### Priority category distribution")
            counts = priority[category_col].fillna("Unclassified").value_counts().reset_index()
            counts.columns = ["Category", "Stations"]
            fig = px.bar(
                counts, x="Category", y="Stations",
                title="Stations by Review Priority",
                template="plotly_dark"
            )
            fig.update_layout(paper_bgcolor="#17243A", plot_bgcolor="#17243A")
            st.plotly_chart(fig, use_container_width=True)

        if score_col:
            ranked = priority.copy()
            ranked[score_col] = pd.to_numeric(ranked[score_col], errors="coerce")
            ranked = ranked.sort_values(score_col, ascending=False)

            if station_col:
                fig = px.bar(
                    ranked.head(15).sort_values(score_col),
                    x=score_col, y=station_col, orientation="h",
                    title="Top 15 Stations for Review",
                    template="plotly_dark"
                )
                fig.update_layout(paper_bgcolor="#17243A", plot_bgcolor="#17243A")
                st.plotly_chart(fig, use_container_width=True)

        st.markdown("#### Station review table")
        search = st.text_input("Search station name")
        filtered = priority.copy()
        if station_col and search:
            filtered = filtered[
                filtered[station_col].astype(str).str.contains(search, case=False, na=False)
            ]
        if score_col:
            filtered = filtered.sort_values(score_col, ascending=False)
        st.dataframe(filtered, use_container_width=True)

        st.warning(
            "This is a provisional review-priority model, not a safety rating, "
            "confirmed failure prediction or automatic maintenance instruction."
        )

# ---------- PAGE 5 ----------
elif page == "Forecasting & Planning":
    st.subheader("Demand Forecasting & Scenario Planning")

    if not forecast.empty:
        date_col = find_col(forecast, ["forecast_month", "month"])
        value_col = find_col(forecast, ["forecast_ridership", "forecast_value", "predicted_ridership"])

        if date_col and value_col:
            temp = forecast.copy()
            temp[date_col] = pd.to_datetime(temp[date_col], errors="coerce")
            temp[value_col] = pd.to_numeric(temp[value_col], errors="coerce")
            temp = temp.dropna(subset=[date_col, value_col])
            fig = px.line(
                temp, x=date_col, y=value_col,
                title="12-Month Ridership Forecast",
                markers=True, template="plotly_dark"
            )
            fig.update_layout(paper_bgcolor="#17243A", plot_bgcolor="#17243A")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.dataframe(forecast, use_container_width=True)
    else:
        st.warning("Forecast dataset was not found.")

    if not scenarios.empty:
        st.markdown("#### Capacity and demand scenarios")
        st.dataframe(scenarios, use_container_width=True)
    else:
        st.info("Capacity scenario summary was not found.")

    st.caption(
        "The forecast uses a consistent 192-station historical cohort. "
        "Scenario pressure is a relative sensitivity indicator, not actual "
        "train capacity utilisation or passenger crowding."
    )

# ---------- FOOTER ----------
st.divider()
st.caption("RAILVISION | Analytical decision-support prototype | NYC MTA public data")
