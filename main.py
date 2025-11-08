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

try:
    if place:
        data = get_data(place,days)
        if selected == "Temperature":
            dates = [da["dt_txt"] for da in data]
            data = [da["main"]["temp"]/10 for da in data]
            # Plot the data
            fig = px.line(x=dates, y=data, labels={'x': 'Date', 'y': selected},
                    title="Weather Forecast")
            st.plotly_chart(fig)

        elif selected =="Sky":
            data = [da["weather"][0]["main"] for da in data]
            script = {"Clouds":r"images\cloud.png",
                    "Clear":r"images\clear.png",
                    "Rain":r"images\rain.png",
                    "Snow":r"images\snow.png"
                    }
            img=  [script[da] for da in data]
            st.image(img, width=100)
except KeyError:
    st.error("Invalid Place! Please enter a valid place name.")



