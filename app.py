import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------
# PAGE SETTINGS
# --------------------------------

st.set_page_config(
    page_title="AI Dynamic Pricing Dashboard",
    page_icon="💰",
    layout="wide"
)

# --------------------------------
# LOAD MODEL
# --------------------------------

model = pickle.load(
open(
"model.pkl",
"rb"
)
)

# --------------------------------
# TITLE
# --------------------------------

st.title(
"💰 AI Dynamic Pricing Dashboard"
)

st.write(
"""
Business pricing recommendation system
powered by Machine Learning
"""
)

st.divider()

# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title(
"📋 Business Parameters"
)

product = st.sidebar.selectbox(
"Product Category",
[
"Electronics",
"Food Delivery",
"Fashion",
"Groceries",
"Accessories"
]
)

demand = st.sidebar.select_slider(
"Current Demand",

options=[
"Very Low",
"Low",
"Medium",
"High",
"Very High"
]
)

weather = st.sidebar.selectbox(
"Weather Condition",

[
"Sunny",
"Cloudy",
"Rainy",
"Storm"
]
)

competitor = st.sidebar.slider(
"Competitor Price (₹)",
1000,
15000,
6000
)

stock = st.sidebar.selectbox(
"Inventory Status",

[
"Very Low",
"Low",
"Normal",
"High"
]
)

time = st.sidebar.selectbox(
"Selling Period",

[
"Morning",
"Afternoon",
"Evening",
"Night"
]
)

# --------------------------------
# CONVERT VALUES
# --------------------------------

demand_map = {

"Very Low":1,
"Low":3,
"Medium":5,
"High":8,
"Very High":10

}

weather_map = {

"Sunny":0,
"Cloudy":0,
"Rainy":1,
"Storm":1

}

stock_map = {

"Very Low":20,
"Low":40,
"Normal":70,
"High":100

}

time_map = {

"Morning":9,
"Afternoon":14,
"Evening":19,
"Night":22

}

demand_num = demand_map[demand]

weather_num = weather_map[weather]

stock_num = stock_map[stock]

time_num = time_map[time]

# --------------------------------
# METRICS
# --------------------------------

a,b,c = st.columns(3)

a.metric(
"Demand",
demand
)

b.metric(
"Inventory",
stock
)

c.metric(
"Competitor Price",
f"₹{competitor}"
)

st.divider()

# --------------------------------
# PREDICT
# --------------------------------

if st.button(
"🚀 Generate Recommended Price"
):

    input_data = pd.DataFrame(
[
[
demand_num,
weather_num,
competitor,
stock_num,
time_num
]
],

columns=[

"demand",
"weather",
"competitor_price",
"stock",
"time"

]

)

    prediction = model.predict(
input_data
)

    price = prediction[0]

# --------------------------------
# RESULT
# --------------------------------

    st.success(
f"""
Recommended Selling Price

₹{price:,.2f}
"""
)

# --------------------------------
# INSIGHTS
# --------------------------------

    st.subheader(
"📈 Business Insights"
)

    if demand_num >= 8:

        st.info(
"High demand detected → Opportunity for premium pricing"
)

    if stock_num <= 40:

        st.warning(
"Low inventory → Maintain higher price"
)

    if competitor > 9000:

        st.write(
"Competitor pricing is premium"
)

    if weather == "Rainy":

        st.write(
"🌧 Weather may affect customer traffic"
)

# --------------------------------
# GRAPH
# --------------------------------

    st.subheader(
"📊 Demand vs Pricing Trend"
)

    fig, ax = plt.subplots(
figsize=(8,5)
)

    x = [
1,
3,
5,
8,
10
]

    y = [

price*0.5,
price*0.7,
price*0.9,
price,
price*1.15

]

    ax.plot(
x,
y,
linewidth=3
)

    ax.set_xlabel(
"Demand Level"
)

    ax.set_ylabel(
"Recommended Price (₹)"
)

    ax.set_title(
"Pricing Recommendation"
)

    st.pyplot(
fig
)

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
"""
Built using:

Python • Pandas • NumPy •
Matplotlib • Scikit-learn •
Streamlit
"""
)

















































































































































































































































































































































































































































































































































































































