import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Manufacturing Analytics Dashboard",
    layout="wide",
    page_icon="🏭"
)

st.title("🏭 Manufacturing Analytics Dashboard")
st.caption("Analytics generated from the manufacturing data pipeline")

# --------------------------------------------------
# PATH SETUP
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "transformed"
OUTPUT_PATH = BASE_DIR / "output"

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

try:
    defects = pd.read_csv(DATA_PATH / "defect_pareto.csv")
    throughput = pd.read_csv(DATA_PATH / "throughput_wip.csv")
    torque = pd.read_csv(DATA_PATH / "spc_torque.csv")
    oee = pd.read_csv(DATA_PATH / "oee_metrics.csv")

except Exception as e:
    st.error(f"⚠️ Error loading data: {e}")
    st.stop()

# --------------------------------------------------
# CLEAN NUMERIC DATA
# --------------------------------------------------

def to_numeric_safe(series):
    return pd.to_numeric(series, errors="coerce")

defects_value_col = defects.columns[1]
throughput_value_col = throughput.columns[1]

defects[defects_value_col] = to_numeric_safe(defects[defects_value_col])
throughput[throughput_value_col] = to_numeric_safe(throughput[throughput_value_col])

# --------------------------------------------------
# FIX OEE (SMART HANDLING)
# --------------------------------------------------

avg_oee_series = pd.Series()

# 🔹 Case 1: Find OEE column automatically
possible_oee_cols = [col for col in oee.columns if "oee" in col.lower()]

if possible_oee_cols:
    oee_column = possible_oee_cols[0]

    oee[oee_column] = (
        oee[oee_column]
        .astype(str)
        .str.replace("%", "", regex=False)
    )

    oee[oee_column] = pd.to_numeric(oee[oee_column], errors="coerce")
    avg_oee_series = oee[oee_column].dropna()

# 🔹 Case 2: Calculate from Availability, Performance, Quality
elif all(col in oee.columns for col in ["Availability", "Performance", "Quality"]):

    for col in ["Availability", "Performance", "Quality"]:
        oee[col] = (
            oee[col]
            .astype(str)
            .str.replace("%", "", regex=False)
        )
        oee[col] = pd.to_numeric(oee[col], errors="coerce")

    oee["OEE_Calc"] = (
        oee["Availability"] *
        oee["Performance"] *
        oee["Quality"]
    ) / 10000

    avg_oee_series = oee["OEE_Calc"].dropna()

# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

if "Line" in throughput.columns:
    selected_lines = st.sidebar.multiselect(
        "Select Production Line",
        options=throughput["Line"].dropna().unique(),
        default=throughput["Line"].dropna().unique()
    )

    throughput = throughput[throughput["Line"].isin(selected_lines)]

    if "Line" in oee.columns:
        oee = oee[oee["Line"].isin(selected_lines)]

# --------------------------------------------------
# KPI METRICS
# --------------------------------------------------

total_defects = int(defects[defects_value_col].sum())
total_production = int(throughput[throughput_value_col].sum())

if not avg_oee_series.empty:
    avg_oee = f"{round(avg_oee_series.mean(), 2)}%"
else:
    avg_oee = "N/A"

c1, c2, c3 = st.columns(3)

c1.metric("🔧 Total Defects", f"{total_defects:,}")
c2.metric("🏭 Total Production", f"{total_production:,}")
c3.metric("⚙ Average OEE", avg_oee)

st.divider()

# --------------------------------------------------
# IMAGE DISPLAY FUNCTION
# --------------------------------------------------

def show_image(title, filename):
    st.subheader(title)

    img_path = OUTPUT_PATH / filename

    if img_path.exists():
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.image(img_path, width=600)
    else:
        st.error(f"❌ {filename} not found in output folder")

# --------------------------------------------------
# DASHBOARD VISUALS
# --------------------------------------------------

show_image("📊 Defect Pareto Analysis", "scenario3.png")
st.divider()

show_image("⚡ Throughput Analysis", "scenario6_1.png")
st.divider()

show_image("📈 OEE Analysis", "scenario6_2.png")
st.divider()

show_image("📊 Production Variance Analysis", "scenario18.png")
st.divider()

show_image("⚖️ Line Balance Efficiency", "scenario20.png")
st.divider()
