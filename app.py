import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(layout="wide")

df = pd.read_csv('India_Census_data_2011')

list_of_states = list(df['State'].unique())
list_of_states.insert(0,'Overall India')

st.sidebar.title("India Data Visualization")
selected_state = st.sidebar.selectbox('Select State',list_of_states)
primary = st.sidebar.selectbox('Primary Parameter',df.columns[5:])
secondary = st.sidebar.selectbox('Secondary Parameter',df.columns[5:])

plot = st.sidebar.button('Plot Graph')

st.title("India Census Data Visualization")
st.text("Primary parameter represents Circle Size   Vs   Secondary parameter represents Circle Color",)


if plot:
    if selected_state == 'Overall India':
        fig = px.scatter_map(df, lat="Latitude", lon="Longitude", zoom=3.5, size=primary,color=secondary,hover_name='District',size_max=35,width=1200,height=700,
                             color_continuous_scale=px.colors.cyclical.IceFire)
        st.plotly_chart(fig, theme=None, use_container_width=True)
    else:
        temp_df = df[df['State'] == selected_state]
        fig = px.scatter_map(temp_df, lat="Latitude", lon="Longitude", zoom=6, size=primary,color=secondary,hover_name='District',size_max=35,width=1200,height=700,
                             color_continuous_scale=px.colors.cyclical.IceFire)
        st.plotly_chart(fig, theme=None, use_container_width=True)