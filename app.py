import streamlit as st
import pandas as pd
import numpy as np

# Set the title of the app
st.title("Simple DataFrame Viewer")

# dispaly simple text
st.write("This app displays a simple DataFrame using Streamlit.")

# Create a simple DataFrame
data = pd.DataFrame({
    'first_column': np.random.randn(10),
    'second_column': np.random.randn(10)
})

# Display the DataFrame in the app
st.write("Here is a simple DataFrame:")
st.dataframe(data)

# create line chart
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)
st.write("Here is a simple line chart:")
st.line_chart(chart_data)