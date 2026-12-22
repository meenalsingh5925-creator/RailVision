from pathlib import Path
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ==========================================================
# RAILVISION | PREMIUM RAILWAY INTELLIGENCE
# ==========================================================

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "processed"

st.set_page_config(
    page_title="RailVision | Railway Intelligence",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# PREMIUM VISUAL DESIGN
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --background: #080F1E;
    --surface: #111D32;
    --surface2: #192A43;
    --border: #304765;
    --text: #F8FAFC;
    --muted: #C0CEE0;
    --blue: #60A5FA;
    --cyan: #2DD4BF;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(ellipse at 12% 0%, rgba(37,99,235,.20), transparent 35%),
        radial-gradient(ellipse at 90% 12%, rgba(20,184,166,.13), transparent 30%),
        linear-gradient(145deg,#080F1E 0%,#0D1930 55%,#091525 100%);
    color: var(--text);
}

/* Text contrast */
h1, h2, h3, h4, h5, h6,
p, label, li, span, div {
    color: inherit;
}

.stMarkdown, .stMarkdown p, .stMarkdown li {
    color: #E2EAF5;
}

[data-testid="stCaptionContainer"] {
    color: #C0CEE0 !important;
}

[data-testid="stWidgetLabel"] p {
    color: #E2EAF5 !important;
    font-weight: 600;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#101F36,#0B1729);
    border-right: 1px solid #304765;
}

[data-testid="stSidebar"] * {
    color: #EAF2FC !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    border-radius: 8px;
    padding: 5px 7px;
}

/* Header */
[data-testid="stHeader"] {
    background: rgba(8,15,30,.88);
}

/* Main title */
h1 {
    font-weight: 800 !important;
    letter-spacing: -1.5px;
}
h2, h3 {
    font-weight: 700 !important;
}

/* Hero */
.rv-hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg,#163A68,#142D4E 55%,#0D4653);
    border: 1px solid #3B6389;
    border-radius: 22px;
    padding: 34px 36px;
    margin: 5px 0 28px;
    box-shadow: 0 15px 45px rgba(0,0,0,.28);
}

.rv-hero:after {
    content: "RV";
    position: absolute;
    right: 40px;
    top: -35px;
    font-size: 190px;
    font-weight: 800;
    color: rgba(255,255,255,.045);
}

.rv-tag {
    color: #5EEAD4 !important;
    font-size: 11px;
    letter-spacing: 3px;
    font-weight: 800;
}

.rv-hero h1 {
    font-size: 43px;
    color: #FFFFFF !important;
    margin: 10px 0;
}

.rv-hero p {
    color: #E1EDF9 !important;
    font-size: 15px;
    max-width: 700px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg,#1B304D,#12243B);
    border: 1px solid #395574;
    border-radius: 16px;
    padding: 19px;
    box-shadow: 0 8px 25px rgba(0,0,0,.18);
}

[data-testid="stMetricLabel"] {
    color: #D0DDED !important;
    font-size: 13px !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 27px !important;
    font-weight: 800 !important;
}

[data-testid="stMetricDelta"] {
    color: #5EEAD4 !important;
}

/* Content cards */
.rv-card {
    background: linear-gradient(145deg,#192D49,#13243A);
    border: 1px solid #385371;
    border-radius: 16px;
    padding: 22px;
    min-height: 140px;
    box-shadow: 0 8px 22px rgba(0,0,0,.17);
}

.rv-card h4 {
    color: #5EEAD4 !important;
    font-size: 13px;
    letter-spacing: 1.5px;
}

.rv-card p {
    color: #E1EAF5 !important;
    font-size: 13px;
}

/* Buttons */
.stButton > button, .stDownloadButton > button {
    background: linear-gradient(110deg,#2563EB,#0D9488);
    color: #FFFFFF !important;
    border: 1px solid #5796E8;
    border-radius: 10px;
    font-weight: 700;
    padding: 9px 18px;
    transition: .2s;
}

.stButton > button:hover, .stDownloadButton > button:hover {
    background: linear-gradient(110deg,#1D4ED8,#0F766E);
    border-color: #7DD3FC;
    transform: translateY(-1px);
}

/* Inputs */
.stTextInput input, .stNumberInput input,
.stDateInput input, .stSelectbox div[data-baseweb="select"] {
    background: #152740 !important;
    color: #FFFFFF !important;
    border: 1px solid #45617F !important;
    border-radius: 9px !important;
}

.stTextInput input::placeholder {
    color: #B5C4D7 !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #395574;
    border-radius: 12px;
    overflow: hidden;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    color: #DCE7F5 !important;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #5EEAD4 !important;
    border-bottom-color: #2DD4BF !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #14243A;
    border: 1px solid #395574;
    border-radius: 12px;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #304765 !important;
}

.rv-footer {
    text-align: center;
    color: #C0CEE0 !important;
    padding: 20px;
    border-top: 1px solid #304765;
    margin-top: 30px;
}

.rv-footer strong {
    color: #5EEAD4 !important;
}

/* Strong chart text contrast */
.js-plotly-plot .plotly text {
    fill: #FFFFFF !important;
}

.js-plotly-plot .xtick text,
.js-plotly-plot .ytick text {
    fill: #FFFFFF !important;
    font-weight: 600 !important;
}

.js-plotly-plot .gtitle {
    fill: #FFFFFF !important;
    font-weight: 800 !important;
}

.js-plotly-plot .legend text {
    fill: #FFFFFF !important;
    font-weight: 600 !important;
}

.js-plotly-plot .axis-title {
    fill: #FFFFFF !important;
    font-weight: 700 !important;
}

.js-plotly-plot .hoverlayer text {
    fill: #111827 !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# DATA ENGINE
# ==========================================================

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

    cols = {
        str(c).lower().strip().replace(" ", "_").replace("-", "_"): c
        for c in df.columns
    }

    for candidate in candidates:
        key = candidate.lower().replace(" ", "_").replace("-", "_")
        if key in cols:
            return cols[key]

    return None

def num(df, col):
    if col and col in df.columns:
        return pd.to_numeric(df[col], errors="coerce")
    return pd.Series(dtype="float64")

def fmt(value):
    if value is None or pd.isna(value):
        return "N/A"
    return f"{value:,.0f}"

def chart(fig, height=430):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#101B2D",
        plot_bgcolor="#101B2D",
        font=dict(
            family="Inter, Arial, sans-serif",
            size=14,
            color="#FFFFFF"
        ),
        title=dict(
            font=dict(size=19, color="#FFFFFF"),
            x=0.02,
            xanchor="left"
        ),
        legend=dict(
            font=dict(size=13, color="#FFFFFF"),
            bgcolor="#17263B",
            bordercolor="#526987",
            borderwidth=1
        ),
        margin=dict(l=65, r=35, t=75, b=65),
        height=height,
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#1D4ED8",
            font=dict(
                color="#111827",
                size=14,
                family="Arial"
            )
        ),
        hovermode="closest"
    )

    fig.update_xaxes(
        title_font=dict(size=14, color="#FFFFFF"),
        tickfont=dict(size=12, color="#FFFFFF"),
        gridcolor="#40516B",
        linecolor="#8CA3BF",
        zerolinecolor="#64748B",
        showline=True,
        automargin=True
    )

    fig.update_yaxes(
        title_font=dict(size=14, color="#FFFFFF"),
        tickfont=dict(size=12, color="#FFFFFF"),
        gridcolor="#40516B",
        linecolor="#8CA3BF",
        zerolinecolor="#64748B",
        showline=True,
        automargin=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "responsive": True
        }
    )
    
def download(df, filename):
    if not df.empty:
        st.download_button(
            "⬇ Download CSV",
            df.to_csv(index=False).encode("utf-8"),
            file_name=filename,
            mime="text/csv"
        )

# ==========================================================
# LOAD ALL PROJECT DATA
# ==========================================================

ridership = load_data("railvision_ridership_cleaned.csv")
priority = load_data("railvision_final_station_priority_model.csv")
forecast = load_data("railvision_12_month_demand_forecast.csv")
equipment = load_data("equipment_type_performance.csv")
infrastructure = load_data("station_infrastructure_performance.csv")
scenarios = load_data("railvision_capacity_scenario_summary.csv")
monthly = load_data("railvision_monthly_network_demand.csv")

# ==========================================================
# NAVIGATION
# ==========================================================

st.sidebar.markdown("""
<div style="padding:15px 0 25px">
<h1 style="font-size:28px;margin:0;color:#FFFFFF">🚆 RAILVISION</h1>
<p style="color:#5EEAD4;letter-spacing:2px;font-size:10px">
NETWORK INTELLIGENCE
</p>
</div>
""",unsafe_allow_html=True)

page = st.sidebar.radio(
    "PLATFORM NAVIGATION",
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
st.sidebar.markdown("### DATA SOURCES")
st.sidebar.caption("NYC MTA Subway Ridership")
st.sidebar.caption("NYC MTA Elevator & Escalator Availability")
st.sidebar.divider()
st.sidebar.markdown("### PLATFORM")
st.sidebar.caption("Historical analytical decision support")
st.sidebar.caption("Not a real-time railway control system")

# ==========================================================
# GLOBAL HERO
# ==========================================================

st.markdown("""
<div class="rv-hero">
    <div class="rv-tag">INTELLIGENCE • ANALYTICS • PLANNING</div>
    <h1>RAILVISION</h1>
    <p>
    Railway Network Intelligence & Infrastructure Reliability Platform.
    A unified analytical workspace for demand, infrastructure,
    station priorities and future planning.
    </p>
</div>
""",unsafe_allow_html=True)

# ==========================================================
# 1. EXECUTIVE OVERVIEW
# ==========================================================

if page == "Executive Overview":

    st.title("Executive Overview")
    st.caption("Network performance at a glance.")

    if ridership.empty:
        st.error("Ridership dataset not found.")
    else:
        r = find_col(ridership,["ridership"])
        s = find_col(ridership,["station_complex_id"])
        m = find_col(ridership,["month"])

        total = num(ridership,r).sum() if r else None
        stations = ridership[s].nunique() if s else None
        months = ridership[m].nunique() if m else None

        a,b,c,d = st.columns(4)
        a.metric("TOTAL RECORDED RIDERSHIP",fmt(total))
        b.metric("STATION COMPLEXES",fmt(stations))
        c.metric("REPORTING MONTHS",fmt(months))
        d.metric("PRIORITY STATIONS",fmt(len(priority)) if not priority.empty else "N/A")

        st.divider()

        left,right = st.columns([1.6,1])

        with left:
            if r and m:
                temp = ridership.copy()
                temp[m] = pd.to_datetime(temp[m],errors="coerce")
                temp[r] = num(temp,r)
                trend = temp.dropna(subset=[m]).groupby(m,as_index=False)[r].sum()

                fig = px.area(
                    trend,x=m,y=r,
                    title="NETWORK RIDERSHIP EVOLUTION",
                    color_discrete_sequence=["#60A5FA"]
                )
                chart(fig)

        with right:
            cat = find_col(priority,[
                "priority_category","priority_level","priority_band"
            ])
            if cat:
                counts = priority[cat].fillna("Unclassified").value_counts()
                fig = px.pie(
                    names=counts.index,
                    values=counts.values,
                    hole=.65,
                    title="STATION PRIORITY MIX",
                    color_discrete_sequence=[
                        "#60A5FA","#2DD4BF","#FBBF24","#94A3B8"
                    ]
                )
                chart(fig)

        st.markdown("## Intelligence Modules")

        x,y,z = st.columns(3)

        with x:
            st.markdown("""
            <div class="rv-card">
            <h4>01 / DEMAND INTELLIGENCE</h4>
            <p>Ridership patterns, passenger demand, borough performance
            and station activity.</p>
            </div>
            """,unsafe_allow_html=True)

        with y:
            st.markdown("""
            <div class="rv-card">
            <h4>02 / ASSET RELIABILITY</h4>
            <p>Elevator and escalator availability, outage exposure
            and infrastructure monitoring.</p>
            </div>
            """,unsafe_allow_html=True)

        with z:
            st.markdown("""
            <div class="rv-card">
            <h4>03 / FUTURE PLANNING</h4>
            <p>Station review prioritisation, demand forecasting
            and scenario comparisons.</p>
            </div>
            """,unsafe_allow_html=True)

        st.info(
            "Forecasting uses a consistent 192-station historical cohort. "
            "Reporting coverage varies across the full network."
        )

# ==========================================================
# 2. RIDERSHIP INTELLIGENCE
# ==========================================================

elif page == "Ridership Intelligence":

    st.title("Ridership Intelligence")
    st.caption("Explore passenger demand by borough, station and month.")

    if ridership.empty:
        st.error("Ridership data unavailable.")
    else:
        df = ridership.copy()
        r = find_col(df,["ridership"])
        m = find_col(df,["month"])
        b = find_col(df,["borough"])
        s = find_col(df,["station_complex"])

        if m:
            df[m] = pd.to_datetime(df[m],errors="coerce")
            dates = df[m].dropna()

            if not dates.empty:
                selected = st.date_input(
                    "Select date range",
                    value=(dates.min().date(),dates.max().date())
                )
                if isinstance(selected,tuple) and len(selected)==2:
                    start,end = selected
                    df = df[
                        (df[m].dt.date>=start) &
                        (df[m].dt.date<=end)
                    ]

        if b:
            boroughs = sorted(df[b].dropna().astype(str).unique())
            chosen = st.multiselect(
                "Select boroughs",boroughs,default=boroughs
            )
            df = df[df[b].astype(str).isin(chosen)]

        if r:
            df[r] = num(df,r)

        a,c,d = st.columns(3)
        a.metric("FILTERED RIDERSHIP",fmt(df[r].sum()) if r else "N/A")
        c.metric("AVERAGE RIDERSHIP",fmt(df[r].mean()) if r else "N/A")
        d.metric("RECORDS",fmt(len(df)))

        st.divider()

        left,right = st.columns(2)

        with left:
            if b and r:
                data = df.groupby(b,as_index=False)[r].sum().sort_values(r,ascending=False)
                fig = px.bar(
                    data,x=b,y=r,
                    title="BOROUGH DEMAND COMPARISON",
                    color=r,color_continuous_scale="Blues"
                )
                chart(fig)

        with right:
            if s and r:
                top = df.groupby(s,as_index=False)[r].sum().nlargest(10,r).sort_values(r)
                fig = px.bar(
                    top,x=r,y=s,orientation="h",
                    title="TOP 10 BUSIEST STATIONS",
                    color=r,color_continuous_scale="Teal"
                )
                chart(fig)

        if m and r:
            trend = df.dropna(subset=[m]).groupby(m,as_index=False)[r].sum()
            fig = px.line(
                trend,x=m,y=r,markers=True,
                title="MONTHLY RIDERSHIP TREND",
                color_discrete_sequence=["#2DD4BF"]
            )
            chart(fig)

        if s and r:
            st.markdown("## Station Performance Ranking")
            table = df.groupby(s,as_index=False)[r].sum().sort_values(r,ascending=False)
            st.dataframe(table,use_container_width=True)
            download(table,"railvision_station_ridership.csv")

# ==========================================================
# 3. INFRASTRUCTURE RELIABILITY
# ==========================================================

elif page == "Infrastructure Reliability":

    st.title("Infrastructure Reliability")
    st.caption("Monitor published elevator and escalator performance.")

    if not equipment.empty:
        st.markdown("## Equipment Performance")
        st.dataframe(equipment,use_container_width=True)

        et = find_col(equipment,["equipment_type","equipment"])
        av = find_col(equipment,[
            "weighted_availability","availability_percent","availability"
        ])

        if et and av:
            temp = equipment.copy()
            temp[av] = num(temp,av)
            fig = px.bar(
                temp,x=et,y=av,color=et,
                title="EQUIPMENT AVAILABILITY COMPARISON",
                color_discrete_sequence=["#60A5FA","#2DD4BF"]
            )
            chart(fig)
    else:
        st.warning("Equipment performance file not found.")

    if not infrastructure.empty:
        st.markdown("## Station Infrastructure Records")

        station = find_col(
            infrastructure,["station_complex","station_name"]
        )
        search = st.text_input("Search station")

        temp = infrastructure.copy()
        if station and search:
            temp = temp[temp[station].astype(str).str.contains(
                search,case=False,na=False
            )]

        st.dataframe(temp,use_container_width=True)
        download(temp,"railvision_infrastructure_review.csv")
    else:
        st.info("Station-level infrastructure summary is unavailable.")

    st.warning(
        "Published availability and outage statistics do not establish "
        "a confirmed failure, safety incident or causal relationship."
    )

# ==========================================================
# 4. STATION PRIORITY REVIEW
# ==========================================================

elif page == "Station Priority Review":

    st.title("Station Priority Review")
    st.caption("Explore the provisional, explainable maintenance review ranking.")

    if priority.empty:
        st.error("Priority model not found.")
    else:
        df = priority.copy()

        score = find_col(df,["priority_score"])
        station = find_col(df,["station_complex","station_name"])
        category = find_col(df,[
            "priority_category","priority_level","priority_band"
        ])

        if score:
            df[score] = num(df,score)
            df = df.sort_values(score,ascending=False)

        a,b,c = st.columns(3)
        a.metric("SCORED STATIONS",fmt(len(df)))
        b.metric("AVERAGE SCORE",f"{df[score].mean():.2f}" if score else "N/A")
        c.metric("MAXIMUM SCORE",f"{df[score].max():.2f}" if score else "N/A")

        st.divider()

        if category:
            categories = sorted(df[category].dropna().astype(str).unique())
            chosen = st.multiselect(
                "Priority categories",categories,default=categories
            )
            df = df[df[category].astype(str).isin(chosen)]

            counts = df[category].value_counts().reset_index()
            counts.columns = ["Category","Stations"]

            fig = px.bar(
                counts,x="Category",y="Stations",
                title="PRIORITY CATEGORY DISTRIBUTION",
                color="Category",
                color_discrete_sequence=[
                    "#EF4444","#F59E0B","#60A5FA","#2DD4BF"
                ]
            )
            chart(fig)

        if station:
            search = st.text_input("Find a station")
            df = df[df[station].astype(str).str.contains(
                search,case=False,na=False
            )]

        if score and station:
            top = df.nlargest(15,score).sort_values(score)
            fig = px.bar(
                top,x=score,y=station,orientation="h",
                title="TOP 15 STATIONS FOR REVIEW",
                color=score,color_continuous_scale="Teal"
            )
            chart(fig)

        st.markdown("## Operational Review Queue")
        st.dataframe(df,use_container_width=True)
        download(df,"railvision_station_priority_review.csv")

        st.info(
            "This is a provisional review-ranking model, not a safety score, "
            "confirmed failure prediction or automatic maintenance instruction."
        )

# ==========================================================
# 5. FORECASTING & PLANNING
# ==========================================================

elif page == "Forecasting & Planning":

    st.title("Forecasting & Planning")
    st.caption("Explore demand forecasts and hypothetical planning scenarios.")

    if not forecast.empty:
        date = find_col(forecast,["forecast_month","month"])
        value = find_col(forecast,[
            "forecast_ridership","forecast_value","predicted_ridership"
        ])

        if date and value:
            df = forecast.copy()
            df[date] = pd.to_datetime(df[date],errors="coerce")
            df[value] = num(df,value)
            df = df.dropna(subset=[date,value])

            if not df.empty:
                a,b,c = st.columns(3)
                a.metric("FORECAST PERIODS",fmt(len(df)))
                b.metric("AVERAGE FORECAST",fmt(df[value].mean()))
                c.metric("FORECAST TOTAL",fmt(df[value].sum()))

                fig = px.line(
                    df,x=date,y=value,markers=True,
                    title="12-MONTH RIDERSHIP FORECAST",
                    color_discrete_sequence=["#2DD4BF"]
                )
                chart(fig)

                st.dataframe(df,use_container_width=True)
                download(df,"railvision_demand_forecast.csv")
        else:
            st.warning("Forecast fields not recognised.")
            st.dataframe(forecast,use_container_width=True)
    else:
        st.warning("Forecast dataset not found.")

    st.divider()

    if not scenarios.empty:
        st.markdown("## Demand & Capacity Scenarios")
        st.dataframe(scenarios,use_container_width=True)

        demand = find_col(scenarios,["demand_scenario"])
        capacity = find_col(scenarios,["capacity_scenario"])
        pressure = find_col(scenarios,[
            "average_relative_pressure_index",
            "maximum_relative_pressure_index"
        ])

        if demand and capacity and pressure:
            temp = scenarios.copy()
            temp[pressure] = num(temp,pressure)
            fig = px.bar(
                temp,x=demand,y=pressure,color=capacity,
                barmode="group",
                title="RELATIVE SCENARIO PRESSURE COMPARISON",
                color_discrete_sequence=["#60A5FA","#2DD4BF","#FBBF24"]
            )
            chart(fig)

        download(scenarios,"railvision_capacity_scenarios.csv")
    else:
        st.info("Scenario summary not found.")

    st.info(
        "Forecasting uses a consistent 192-station cohort. Scenario pressure "
        "is a relative sensitivity measure, not actual train capacity "
        "utilisation or passenger crowding."
    )

# ==========================================================
# 6. DATA EXPLORER
# ==========================================================

elif page == "Data Explorer":

    st.title("Data Explorer")
    st.caption("Inspect, understand and export processed datasets.")

    files = sorted(DATA.glob("*.csv"))

    if not files:
        st.error("No processed CSV files found.")
    else:
        st.metric("AVAILABLE DATASETS",len(files))

        selected = st.selectbox(
            "Select dataset",[f.name for f in files]
        )
        df = load_data(selected)

        if not df.empty:
            a,b,c = st.columns(3)
            a.metric("ROWS",fmt(len(df)))
            b.metric("COLUMNS",fmt(len(df.columns)))
            c.metric("MISSING VALUES",fmt(df.isna().sum().sum()))

            st.markdown("## Dataset Preview")
            st.dataframe(df.head(1000),use_container_width=True)

            st.markdown("## Data Schema")
            schema = pd.DataFrame({
                "Column":df.columns,
                "Data Type":df.dtypes.astype(str).values,
                "Missing Values":df.isna().sum().values,
                "Unique Values":df.nunique().values
            })
            st.dataframe(schema,use_container_width=True)

            download(df,selected.replace(".csv","_export.csv"))
        else:
            st.warning("Dataset could not be loaded.")

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("""
<div class="rv-footer">
<strong>RAILVISION</strong><br>
Railway Network Intelligence & Infrastructure Reliability<br>
Python • Pandas • Plotly • Streamlit • NYC MTA Public Data
</div>
""",unsafe_allow_html=True)

