
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# RAILVISION | RAILWAY NETWORK INTELLIGENCE PLATFORM
# =====================================================

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"

st.set_page_config(
    page_title="RailVision | Network Intelligence",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- DESIGN SYSTEM --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background: #091321;
    color: #F8FAFC;
}
[data-testid="stSidebar"] {
    background: #101D32;
    border-right: 1px solid #263B57;
}
[data-testid="stHeader"] {
    background: rgba(9,19,33,0.95);
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg,#192C46,#132239);
    border: 1px solid #2A4260;
    border-radius: 14px;
    padding: 18px;
}
[data-testid="stMetricLabel"] {
    color: #9DB1C9;
}
[data-testid="stMetricValue"] {
    color: #F8FAFC;
    font-weight: 800;
}
h1,h2,h3 {
    color: #F8FAFC;
    font-weight: 700;
}
p, label {
    color: #C3D0E0;
}
.stButton > button, .stDownloadButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #1D4ED8;
    color: white;
}
hr {
    border-color: #263B57;
}
.rv-hero {
    background: linear-gradient(115deg,#193457,#142640 65%,#104052);
    border: 1px solid #315477;
    border-radius: 18px;
    padding: 30px;
    margin-bottom: 24px;
}
.rv-tag {
    color: #55D6C2;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}
.rv-description {
    color: #B7C8DC;
    font-size: 14px;
}
.rv-card {
    background: #14243A;
    border: 1px solid #2A4260;
    border-radius: 14px;
    padding: 20px;
}
.rv-card h4 {
    color: #55D6C2;
}
</style>
""", unsafe_allow_html=True)

# -------------------- DATA ENGINE --------------------

@st.cache_data(show_spinner=False)
def load_data(filename):
    path = DATA / filename
    if not path.exists():
        return pd.DataFrame()
    try:
        return pd.read_csv(path, low_memory=False)
    except Exception:
        return pd.DataFrame()

def find_col(df, candidates):
    if df.empty:
        return None

    normalized = {
        str(c).lower().strip().replace(" ", "_").replace("-", "_"): c
        for c in df.columns
    }

    for candidate in candidates:
        key = candidate.lower().replace(" ", "_").replace("-", "_")
        if key in normalized:
            return normalized[key]

    return None

def num(df, col):
    if col and col in df.columns:
        return pd.to_numeric(df[col], errors="coerce")
    return pd.Series(dtype="float64")

def fmt(value):
    if value is None or pd.isna(value):
        return "N/A"
    return f"{value:,.0f}"

def chart(fig, height=400):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#14243A",
        plot_bgcolor="#14243A",
        font=dict(color="#DCE7F5", family="Inter"),
        margin=dict(l=20, r=20, t=65, b=25),
        height=height,
        legend=dict(orientation="h", y=-0.2)
    )
    fig.update_xaxes(gridcolor="#293E58")
    fig.update_yaxes(gridcolor="#293E58")
    st.plotly_chart(fig, use_container_width=True)

def download(df, filename):
    if not df.empty:
        st.download_button(
            "Download CSV",
            df.to_csv(index=False).encode("utf-8"),
            file_name=filename,
            mime="text/csv"
        )

# -------------------- LOAD DATASETS --------------------

ridership = load_data("railvision_ridership_cleaned.csv")
priority = load_data("railvision_final_station_priority_model.csv")
forecast = load_data("railvision_12_month_demand_forecast.csv")
equipment = load_data("equipment_type_performance.csv")
infrastructure = load_data("station_infrastructure_performance.csv")
scenarios = load_data("railvision_capacity_scenario_summary.csv")
monthly = load_data("railvision_monthly_network_demand.csv")

# -------------------- NAVIGATION --------------------

st.sidebar.markdown("""
<div style="padding:12px 0 22px">
<h1 style="font-size:27px;margin:0">🚆 RAILVISION</h1>
<p style="color:#55D6C2;font-size:10px;letter-spacing:2px">
RAILWAY INTELLIGENCE
</p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Ridership Intelligence",
        "Infrastructure Reliability",
        "Station Priority Review",
        "Forecasting & Planning",
        "Data Explorer"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("**DATA SOURCES**")
st.sidebar.caption("NYC MTA Subway Ridership")
st.sidebar.caption("NYC MTA Elevator & Escalator Availability")
st.sidebar.divider()
st.sidebar.caption("Analytical decision-support platform")
st.sidebar.caption("Historical public data — not real-time.")

# -------------------- GLOBAL HEADER --------------------

st.markdown("""
<div class="rv-hero">
    <div class="rv-tag">RAILWAY NETWORK INTELLIGENCE PLATFORM</div>
    <h1 style="font-size:36px;margin:8px 0">RAILVISION</h1>
    <div class="rv-description">
    Understand demand. Monitor infrastructure.
    Prioritise operational reviews. Plan ahead.
    </div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# 1. EXECUTIVE OVERVIEW
# =====================================================

if page == "Executive Overview":

    st.title("Executive Overview")
    st.caption("A consolidated view of network demand and infrastructure priorities.")

    if ridership.empty:
        st.error("Ridership dataset is missing.")
    else:
        r = find_col(ridership, ["ridership"])
        s = find_col(ridership, ["station_complex_id"])
        m = find_col(ridership, ["month"])

        total = num(ridership, r).sum() if r else None
        stations = ridership[s].nunique() if s else None
        months = ridership[m].nunique() if m else None

        a, b, c, d = st.columns(4)
        a.metric("Recorded Ridership", fmt(total))
        b.metric("Station Complexes", fmt(stations))
        c.metric("Reporting Months", fmt(months))
        d.metric("Priority Stations", fmt(len(priority)) if not priority.empty else "N/A")

        st.divider()

        left, right = st.columns([1.6, 1])

        with left:
            if r and m:
                temp = ridership.copy()
                temp[m] = pd.to_datetime(temp[m], errors="coerce")
                temp[r] = num(temp, r)
                trend = temp.dropna(subset=[m]).groupby(m, as_index=False)[r].sum()
                fig = px.area(
                    trend, x=m, y=r,
                    title="Monthly Network Ridership",
                    color_discrete_sequence=["#3B82F6"]
                )
                chart(fig)

        with right:
            cat = find_col(priority, ["priority_category", "priority_level", "priority_band"])
            if cat:
                counts = priority[cat].fillna("Unclassified").value_counts()
                fig = px.pie(
                    names=counts.index,
                    values=counts.values,
                    hole=0.65,
                    title="Station Priority Distribution",
                    color_discrete_sequence=["#2563EB", "#14B8A6", "#F59E0B", "#64748B"]
                )
                chart(fig)

        st.markdown("### Intelligence modules")

        x, y, z = st.columns(3)

        with x:
            st.markdown("""
            <div class="rv-card">
            <h4>01 | RIDERSHIP</h4>
            Historical demand, station activity and borough comparisons.
            </div>
            """, unsafe_allow_html=True)

        with y:
            st.markdown("""
            <div class="rv-card">
            <h4>02 | INFRASTRUCTURE</h4>
            Elevator and escalator availability and outage analysis.
            </div>
            """, unsafe_allow_html=True)

        with z:
            st.markdown("""
            <div class="rv-card">
            <h4>03 | PLANNING</h4>
            Station review priorities and demand scenario analysis.
            </div>
            """, unsafe_allow_html=True)

        st.info(
            "The demand forecast uses a consistent 192-station cohort. "
            "Network reporting coverage varies over time."
        )

# =====================================================
# 2. RIDERSHIP INTELLIGENCE
# =====================================================

elif page == "Ridership Intelligence":

    st.title("Ridership Intelligence")
    st.caption("Explore demand patterns across time, boroughs and stations.")

    if ridership.empty:
        st.error("Ridership data unavailable.")
    else:
        df = ridership.copy()
        r = find_col(df, ["ridership"])
        m = find_col(df, ["month"])
        b = find_col(df, ["borough"])
        s = find_col(df, ["station_complex"])

        if m:
            df[m] = pd.to_datetime(df[m], errors="coerce")
            dates = df[m].dropna()

            if not dates.empty:
                selected = st.date_input(
                    "Analysis period",
                    value=(dates.min().date(), dates.max().date())
                )
                if isinstance(selected, tuple) and len(selected) == 2:
                    start, end = selected
                    df = df[
                        (df[m].dt.date >= start) &
                        (df[m].dt.date <= end)
                    ]

        if b:
            boroughs = sorted(df[b].dropna().astype(str).unique())
            chosen = st.multiselect("Borough filter", boroughs, default=boroughs)
            df = df[df[b].astype(str).isin(chosen)]

        if r:
            df[r] = num(df, r)

        a, c, d = st.columns(3)
        a.metric("Filtered Ridership", fmt(df[r].sum()) if r else "N/A")
        c.metric("Average Station-Month Ridership", fmt(df[r].mean()) if r else "N/A")
        d.metric("Records", fmt(len(df)))

        st.divider()

        left, right = st.columns(2)

        with left:
            if b and r:
                data = df.groupby(b, as_index=False)[r].sum().sort_values(r, ascending=False)
                fig = px.bar(
                    data, x=b, y=r,
                    title="Ridership by Borough",
                    color=r,
                    color_continuous_scale="Blues"
                )
                chart(fig)

        with right:
            if s and r:
                top = df.groupby(s, as_index=False)[r].sum().nlargest(10, r).sort_values(r)
                fig = px.bar(
                    top, x=r, y=s,
                    orientation="h",
                    title="Top 10 Busiest Stations",
                    color=r,
                    color_continuous_scale="Teal"
                )
                chart(fig)

        if m and r:
            trend = df.dropna(subset=[m]).groupby(m, as_index=False)[r].sum()
            fig = px.line(
                trend, x=m, y=r,
                markers=True,
                title="Monthly Passenger Demand",
                color_discrete_sequence=["#14B8A6"]
            )
            chart(fig)

        if s and r:
            st.markdown("### Station performance ranking")
            table = df.groupby(s, as_index=False)[r].sum().sort_values(r, ascending=False)
            st.dataframe(table, use_container_width=True)
            download(table, "railvision_station_ridership.csv")

# =====================================================
# 3. INFRASTRUCTURE RELIABILITY
# =====================================================

elif page == "Infrastructure Reliability":

    st.title("Infrastructure Reliability")
    st.caption("Monitor elevator and escalator availability and performance.")

    if not equipment.empty:
        st.markdown("### Equipment performance")
        st.dataframe(equipment, use_container_width=True)

        et = find_col(equipment, ["equipment_type", "equipment"])
        av = find_col(
            equipment,
            ["weighted_availability", "availability_percent", "availability"]
        )

        if et and av:
            temp = equipment.copy()
            temp[av] = pd.to_numeric(temp[av], errors="coerce")
            fig = px.bar(
                temp, x=et, y=av,
                color=et,
                title="Equipment Availability Comparison",
                color_discrete_sequence=["#3B82F6", "#14B8A6"]
            )
            chart(fig)
    else:
        st.warning("Equipment summary file not found.")

    if not infrastructure.empty:
        st.markdown("### Station infrastructure records")

        station = find_col(infrastructure, ["station_complex", "station_name"])
        search = st.text_input("Search station")

        temp = infrastructure.copy()
        if station and search:
            temp = temp[temp[station].astype(str).str.contains(search, case=False, na=False)]

        st.dataframe(temp, use_container_width=True)
        download(temp, "railvision_infrastructure_review.csv")
    else:
        st.info("Station-level infrastructure summary is unavailable.")

    st.warning(
        "Availability and outage statistics are based on published MTA records. "
        "They are not direct safety ratings or confirmed failure predictions."
    )

# =====================================================
# 4. STATION PRIORITY REVIEW
# =====================================================

elif page == "Station Priority Review":

    st.title("Station Priority Review")
    st.caption("Explore the explainable station maintenance review ranking.")

    if priority.empty:
        st.error("Priority model dataset not found.")
    else:
        df = priority.copy()

        score = find_col(df, ["priority_score"])
        station = find_col(df, ["station_complex", "station_name"])
        category = find_col(df, ["priority_category", "priority_level", "priority_band"])

        if score:
            df[score] = pd.to_numeric(df[score], errors="coerce")
            df = df.sort_values(score, ascending=False)

        a, b, c = st.columns(3)
        a.metric("Scored Stations", fmt(len(df)))
        b.metric("Average Score", f"{df[score].mean():.2f}" if score else "N/A")
        c.metric("Maximum Score", f"{df[score].max():.2f}" if score else "N/A")

        st.divider()

        if category:
            categories = sorted(df[category].dropna().astype(str).unique())
            selected = st.multiselect("Priority category", categories, default=categories)
            df = df[df[category].astype(str).isin(selected)]

            counts = df[category].value_counts().reset_index()
            counts.columns = ["Category", "Stations"]

            fig = px.bar(
                counts, x="Category", y="Stations",
                title="Priority Category Distribution",
                color="Category",
                color_discrete_sequence=["#EF4444", "#F59E0B", "#3B82F6", "#14B8A6"]
            )
            chart(fig)

        if station:
            search = st.text_input("Search station name")
            df = df[df[station].astype(str).str.contains(search, case=False, na=False)]

        if score and station:
            top = df.nlargest(15, score).sort_values(score)
            fig = px.bar(
                top, x=score, y=station,
                orientation="h",
                title="Top 15 Stations for Review",
                color=score,
                color_continuous_scale="Teal"
            )
            chart(fig)

        st.markdown("### Operational review queue")
        st.dataframe(df, use_container_width=True)
        download(df, "railvision_station_priority_review.csv")

        st.info(
            "The priority score is a provisional review-ranking tool, "
            "not a safety rating or confirmed failure prediction."
        )

# =====================================================
# 5. FORECASTING & PLANNING
# =====================================================

elif page == "Forecasting & Planning":

    st.title("Forecasting & Planning")
    st.caption("Review future demand projections and hypothetical scenarios.")

    if not forecast.empty:
        date = find_col(forecast, ["forecast_month", "month"])
        value = find_col(
            forecast,
            ["forecast_ridership", "forecast_value", "predicted_ridership"]
        )

        if date and value:
            df = forecast.copy()
            df[date] = pd.to_datetime(df[date], errors="coerce")
            df[value] = pd.to_numeric(df[value], errors="coerce")
            df = df.dropna(subset=[date, value])

            if not df.empty:
                a, b, c = st.columns(3)
                a.metric("Forecast Periods", fmt(len(df)))
                b.metric("Average Forecast", fmt(df[value].mean()))
                c.metric("Forecast Total", fmt(df[value].sum()))

                fig = px.line(
                    df, x=date, y=value,
                    markers=True,
                    title="12-Month Ridership Forecast",
                    color_discrete_sequence=["#14B8A6"]
                )
                chart(fig)

                st.dataframe(df, use_container_width=True)
                download(df, "railvision_demand_forecast.csv")
        else:
            st.warning("Forecast columns were not recognised.")
            st.dataframe(forecast, use_container_width=True)
    else:
        st.warning("Forecast dataset not found.")

    st.divider()

    if not scenarios.empty:
        st.markdown("### Demand and capacity scenarios")
        st.dataframe(scenarios, use_container_width=True)

        demand = find_col(scenarios, ["demand_scenario"])
        capacity = find_col(scenarios, ["capacity_scenario"])
        pressure = find_col(
            scenarios,
            ["average_relative_pressure_index", "maximum_relative_pressure_index"]
        )

        if demand and capacity and pressure:
            temp = scenarios.copy()
            temp[pressure] = pd.to_numeric(temp[pressure], errors="coerce")
            fig = px.bar(
                temp, x=demand, y=pressure, color=capacity,
                barmode="group",
                title="Relative Scenario Pressure",
                color_discrete_sequence=["#3B82F6", "#14B8A6", "#F59E0B"]
            )
            chart(fig)

        download(scenarios, "railvision_capacity_scenarios.csv")
    else:
        st.info("Scenario summary dataset not found.")

    st.info(
        "Forecasting uses a consistent 192-station cohort. "
        "Scenario pressure is a relative sensitivity indicator, "
        "not actual train capacity utilisation or passenger crowding."
    )

# =====================================================
# 6. DATA EXPLORER
# =====================================================

elif page == "Data Explorer":

    st.title("Data Explorer")
    st.caption("Inspect, analyse and export processed project datasets.")

    files = sorted(DATA.glob("*.csv"))

    if not files:
        st.error("No processed CSV files found.")
    else:
        st.metric("Available datasets", len(files))

        selected = st.selectbox("Choose dataset", [f.name for f in files])
        df = load_data(selected)

        if not df.empty:
            a, b, c = st.columns(3)
            a.metric("Rows", fmt(len(df)))
            b.metric("Columns", fmt(len(df.columns)))
            c.metric("Missing Values", fmt(df.isna().sum().sum()))

            st.markdown("### Dataset preview")
            st.dataframe(df.head(1000), use_container_width=True)

            st.markdown("### Schema and data quality")
            schema = pd.DataFrame({
                "Column": df.columns,
                "Data Type": df.dtypes.astype(str).values,
                "Missing Values": df.isna().sum().values,
                "Unique Values": df.nunique().values
            })
            st.dataframe(schema, use_container_width=True)

            download(df, selected.replace(".csv", "_export.csv"))
        else:
            st.warning("Dataset could not be read.")

# ------------------------- FOOTER -------------------------

st.divider()

st.markdown("""
<div style="text-align:center;color:#91A4BD;padding:12px">
<b style="color:#55D6C2">RAILVISION</b><br>
Railway Network Intelligence & Infrastructure Reliability<br>
<small>Python • Pandas • Plotly • Streamlit • NYC MTA Public Data</small>
</div>
""", unsafe_allow_html=True)
