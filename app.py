import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# -------------------------
# PAGE SETUP
# -------------------------
st.set_page_config(page_title="HousingPulse Dashboard", layout="wide")

st.title("🏠 HousingPulse Dashboard")
st.write("Analyze the relationship between rent and housing prices across U.S states.")

# -------------------------
# LOAD DATA
# -------------------------
@st.cache_data
def load_data():
    hud = pd.read_excel("FY26_FMRs.xlsx")
    hpi = pd.read_excel("hpi_po_state.xlsx")
    return hud, hpi

hud, hpi = load_data()

# -------------------------
# CLEAN DATA
# -------------------------
hud.columns = hud.columns.str.strip()
hpi.columns = hpi.columns.str.strip()

hud["state"] = hud["state"].astype(str).str.strip()
hpi["state"] = hpi["state"].astype(str).str.strip()

hud["fmr_2"] = pd.to_numeric(hud["fmr_2"], errors="coerce")
hpi["index_nsa"] = pd.to_numeric(hpi["index_nsa"], errors="coerce")

# -------------------------
# AGGREGATE DATA
# -------------------------
hud_grouped = hud.groupby("state")["fmr_2"].mean().reset_index()
hud_grouped.rename(columns={"fmr_2": "avg_rent_2br"}, inplace=True)

hpi_grouped = hpi.groupby("state")["index_nsa"].mean().reset_index()
hpi_grouped.rename(columns={"index_nsa": "avg_hpi"}, inplace=True)

merged = pd.merge(hud_grouped, hpi_grouped, on="state")

# -------------------------
# SIDEBAR FILTER
# -------------------------
st.sidebar.header("Filters")

selected_states = st.sidebar.multiselect(
    "Select States",
    options=merged["state"].unique(),
    default=merged["state"].unique()
)

filtered = merged[merged["state"].isin(selected_states)]

# -------------------------
# SHOW DATA
# -------------------------
st.subheader("📊 Data Preview")
st.dataframe(filtered)

# -------------------------
# SCATTER PLOT
# -------------------------
st.subheader("📈 Rent vs Housing Price Index")

fig, ax = plt.subplots()

ax.scatter(filtered["avg_hpi"], filtered["avg_rent_2br"])

for i, txt in enumerate(filtered["state"]):
    ax.text(filtered["avg_hpi"].iloc[i], filtered["avg_rent_2br"].iloc[i], txt, fontsize=8)

ax.set_xlabel("Average Housing Price Index")
ax.set_ylabel("Average 2BR Rent")
ax.set_title("Housing Price vs Rent by State")

st.pyplot(fig)

# -------------------------
# INSIGHTS
# -------------------------
st.subheader("💡 Insights")
st.write("""
- This chart shows the relationship between housing prices and rental prices.
- States with higher HPI generally tend to have higher rent.
- This helps identify affordability trends across regions.
""")

# -------------------------
# FUTURE FEATURES NOTE
# -------------------------
st.subheader("🚧 Coming Soon")
st.write("""
- User login system
- Alert notifications
- Cloud database integration
- Real-time data updates
""")