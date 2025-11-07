import streamlit as st
import pandas as pd
import plotly.express as px
from backend import get_data

st.title("Weather Forcasting Data Viewer")

place=st.text_input("Enter the place:", key="place")

days = st.slider("select number of days to be forcasted:",min_value=1,
                 max_value=5,value=1,step=1,key="days")

selected = st.selectbox("select the data to view:",("Temperature","Sky"),key="types")

st.header(f"{selected} Forcasting Data for {place} for next {days} days")


# Sample weather data
data = get_data(place,days,selected)
# Plot the data
fig = px.line(data , x="Day", y=["Temperature (°C)", "Humidity (%)"],
               title="Weather Forecast")
st.plotly_chart(fig)
