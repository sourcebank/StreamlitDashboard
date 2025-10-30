import streamlit as st
import pandas as pd

st.title("Greater Goods Cellular Hubs Status")

# Sample data
hubs_data = [
    {"Hub": "Hub 1", "ICCID": 125284755, "Duration": "1 day 30 mins",
     "Gap 1 hour": "NO", "Gap 2 hours": "NO", "Gap 4 hours": "NO",
     "Gap 6 hours": "NO", "Gap 12 hours": "NO", "Gap 16 hours": "NO",
     "Gap 1 day": "NO", "Gap 2 days": "NO"},
    {"Hub": "Hub 2", "ICCID": "456456456", "Duration": "2 days 15 mins",
     "Gap 1 hour": "YES", "Gap 2 hours": "NO", "Gap 4 hours": "YES",
     "Gap 6 hours": "NO", "Gap 12 hours": "YES", "Gap 16 hours": "NO",
     "Gap 1 day": "YES", "Gap 2 days": "NO"},
    {"Hub": "Hub 3", "ICCID": "789789789", "Duration": "3 hours 20 mins",
     "Gap 1 hour": "NO", "Gap 2 hours": "YES", "Gap 4 hours": "NO",
     "Gap 6 hours": "YES", "Gap 12 hours": "NO", "Gap 16 hours": "NO",
     "Gap 1 day": "NO", "Gap 2 days": "NO"},
]

df = pd.DataFrame(hubs_data)

# Function to color gaps
def color_gaps(val):
    if val == "NO":
        return 'background-color: green; color: white; font-weight: bold; text-align: center;'
    elif val == "YES":
        return 'background-color: red; color: white; font-weight: bold; text-align: center;'
    else:
        return 'text-align: center;'

gap_columns = ["Gap 1 hour", "Gap 2 hours", "Gap 4 hours", "Gap 6 hours",
               "Gap 12 hours", "Gap 16 hours", "Gap 1 day", "Gap 2 days"]

# Apply coloring
styled_df = df.copy()
for col in gap_columns:
    styled_df[col] = styled_df[col].apply(lambda x: f'<td style="{color_gaps(x)}">{x}</td>')

# Build HTML table manually
html_table = '<table style="width:150%; border-collapse: collapse;" border="1">'  # 50% wider
# Header
html_table += '<tr>' + ''.join([
    f'<th style="padding:8px; text-align:center; font-weight:bold;">{col}</th>'
    for col in df.columns
]) + '</tr>'
# Rows
for i in range(len(df)):
    html_table += '<tr>'
    for col in df.columns:
        if col in gap_columns:
            html_table += styled_df[col].iloc[i]  # already wrapped in <td>
        else:
            html_table += f'<td style="padding:8px; text-align:center;">{df[col].iloc[i]}</td>'
    html_table += '</tr>'
html_table += '</table>'

# Render full table
st.markdown(html_table, unsafe_allow_html=True)
