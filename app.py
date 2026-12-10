import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page setup
st.set_page_config(page_title="WanderWays Delay Analysis", layout="wide")

st.title("✈️ WanderWays Booking Operations: Delay Bottleneck Analysis")
st.markdown("### Overview of Booking Process Delays")

st.write("""
This dashboard shows the analysis of the WanderWays booking data. 
The goal is to identify where delays happen and how they changed over time.
""")

# --- Section 1: Key Findings ---
st.header("1. Key Findings Summary")
st.markdown("""
- **Slowest Stage:** The customer follow-up stage has the highest average delay (~95+ hours), followed by the supplier reply stage (~65 hours).
- **Slowest Supplier:** All suppliers show a similar average delay (around 33 hours per stage). The delay is a systemic process issue.
- **Time-Series Trend:** The 3-week rolling average shows that follow-up and reply delays consistently remain high throughout the timeline without improvement.
""")

# --- Section 2: Charts ---
st.header("2. Analysis Charts")

# Load local image (jo humne GitHub par upload ki thi)
st.subheader("Delay Trend Over Time (Weekly Average with 3-Week Rolling Average)")
st.image("charts/delay_trend_chart.png", use_column_width=True)

st.subheader("Delay by Stage and Supplier")
st.write("(Detailed charts are available in the combined PDF in the repository)")
st.markdown("[Click here to view the full charts PDF](https://github.com/muneebrehman5717-cell/Wander_ways_delay_Analysis/blob/main/charts/task%202%20.pdf)")

# --- Section 3: Improvement Actions ---
st.header("3. Recommended Improvement Actions")
st.markdown("""
1. **Automate Follow-ups:** Implement an automated reminder system for customers.
2. **Set Supplier SLAs:** Give suppliers a clear target (e.g., reply within 24-48 hours).
3. **Use a Shared Dashboard:** Create a real-time tracking system for the operations team.
""")

# --- Footer ---
st.markdown("---")
st.write("Data Note: All records are generated sample data.")
