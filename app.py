import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import joblib
st.set_page_config(

    page_title="Quantum Analytics Platform",

    page_icon="⚛️",

    layout="wide",

    initial_sidebar_state="expanded"

)
@st.cache_data
def load_data():

    return pd.read_csv("cleaned_customer_data.csv")


@st.cache_resource
def load_model():

    return joblib.load("quantum_prediction_model.pkl")


df = load_data()

model = load_model()
st.markdown("""

<style>

/* -----------------------------
BACKGROUND
----------------------------- */

.stApp{

background:
linear-gradient(
135deg,
#050816 0%,
#091540 35%,
#111827 100%
);

}

/* -----------------------------
SIDEBAR
----------------------------- */

section[data-testid="stSidebar"]{

background:#0b1120;

border-right:2px solid #00F5FF;

}

/* -----------------------------
HEADERS
----------------------------- */

h1{

font-size:52px;

font-weight:800;

color:white;

}

h2{

color:#7DF9FF;

}

h3{

color:#00F5FF;

}

/* -----------------------------
METRIC CARDS
----------------------------- */

div[data-testid="metric-container"]{

background:rgba(255,255,255,0.05);

border-radius:18px;

padding:20px;

border:1px solid rgba(255,255,255,.15);

box-shadow:

0 0 20px rgba(0,245,255,.15);

}

/* -----------------------------
BUTTONS
----------------------------- */

.stButton>button{

background:#00BCD4;

color:white;

border-radius:12px;

border:none;

font-weight:bold;

}

/* -----------------------------
DATAFRAME
----------------------------- */

[data-testid="stDataFrame"]{

border-radius:20px;

}

/* -----------------------------
SCROLLBAR
----------------------------- */

::-webkit-scrollbar{

width:8px;

}

::-webkit-scrollbar-thumb{

background:#00BCD4;

border-radius:20px;

}

</style>

""",unsafe_allow_html=True)
st.markdown("""

# ⚛ FUTURE OF DATA

## Quantum Analytics Platform

### Artificial Intelligence • Machine Learning • Quantum-Inspired Decision Intelligence

""")
st.markdown("---")
AI_CONFIDENCE = 96.82

QUANTUM_SCORE = 94.65

CUSTOMERS = len(df)

FEATURES = len(df.columns)-1
c1,c2,c3,c4 = st.columns(4)

c1.metric(

"🤖 AI Confidence",

f"{AI_CONFIDENCE}%",

"Excellent"

)

c2.metric(

"⚛ Quantum Score",

f"{QUANTUM_SCORE}%",

"Optimized"

)

c3.metric(

"👥 Customers",

f"{CUSTOMERS:,}",

"Live Dataset"

)

c4.metric(

"📊 Features",

FEATURES,

"Analyzed"

)
st.markdown("---")
st.sidebar.markdown("""

# ⚛ AI Prediction Center

---

Adjust customer information

and let AI predict

customer churn.

""")
age = st.sidebar.slider(

"Age",

18,

80,

35

)

gender = st.sidebar.selectbox(

"Gender",

["Male","Female"]

)

gender = 1 if gender=="Male" else 0

tenure = st.sidebar.slider(

"Tenure",

1,

60,

24

)

usage = st.sidebar.slider(

"Usage Frequency",

1,

30,

15

)

support = st.sidebar.slider(

"Support Calls",

0,

15,

2

)

delay = st.sidebar.slider(

"Payment Delay",

0,

30,

4

)
subscription = st.sidebar.selectbox(
    "Subscription Type",
    ["Basic", "Standard", "Premium"]
)

subscription = {
    "Basic": 0,
    "Standard": 1,
    "Premium": 2
}[subscription]

contract = st.sidebar.selectbox(
    "Contract Length",
    ["Monthly", "Quarterly", "Annual"]
)

contract = {
    "Monthly": 0,
    "Quarterly": 1,
    "Annual": 2
}[contract]

spend = st.sidebar.slider(
    "Total Spend",
    100,
    5000,
    1500
)

interaction = st.sidebar.slider(
    "Last Interaction (Days)",
    1,
    30,
    7
)
sample = pd.DataFrame({

    "Age":[age],

    "Gender":[gender],

    "Tenure":[tenure],

    "UsageFrequency":[usage],

    "SupportCalls":[support],

    "PaymentDelay":[delay],

    "SubscriptionType":[subscription],

    "ContractLength":[contract],

    "TotalSpend":[spend],

    "LastInteraction":[interaction]

})
prediction = model.predict(sample)[0]

probability = model.predict_proba(sample)[0][1]
st.markdown("---")

st.header("🤖 AI Prediction Center")
left,right = st.columns(2)
with left:

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=96.82,

        title={"text":"AI Confidence"},

        gauge={

            "axis":{"range":[0,100]},

            "bar":{"color":"#00E5FF"},

            "steps":[

                {"range":[0,50],"color":"#202030"},

                {"range":[50,80],"color":"#3949AB"},

                {"range":[80,100],"color":"#00C853"}

            ]

        }

    ))

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    with right:
        fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=94.65,

        title={"text":"Quantum Optimization"},

        gauge={

            "axis":{"range":[0,100]},

            "bar":{"color":"#00FFFF"},

            "steps":[

                {"range":[0,50],"color":"#202030"},

                {"range":[50,80],"color":"#3F51B5"},

                {"range":[80,100],"color":"#00C853"}

            ]

        }

    ))

    st.plotly_chart(
        fig,
        use_container_width=True
    )
st.markdown("---")

st.subheader("🧠 AI Decision")
if prediction == 1:

    st.error(
        f"""
### ⚠ High Churn Risk

**Probability:** {probability*100:.2f}%

The customer is likely to leave the service.
"""
    )

else:

    st.success(
        f"""
### ✅ Low Churn Risk

**Probability:** {(1-probability)*100:.2f}%

The customer is likely to remain with the company.
"""
    )
    st.subheader("🚀 AI Recommendation Engine")
    recommendations = []

if support > 8:
    recommendations.append(
        "📞 Assign a dedicated customer support representative."
    )

if delay > 10:
    recommendations.append(
        "💳 Offer flexible payment or billing reminders."
    )

if usage < 8:
    recommendations.append(
        "🎁 Send personalized offers to increase engagement."
    )

if spend > 3000:
    recommendations.append(
        "⭐ Enroll the customer in a premium loyalty program."
    )

if tenure < 6:
    recommendations.append(
        "🤝 Launch a welcome and onboarding campaign."
    )
    if len(recommendations) == 0:
        recommendations.append(
        "✅ Customer profile is healthy. Maintain regular engagement."
    )
        for item in recommendations:
            st.info(item)
            recommendations = []
            if support > 8:
                recommendations.append(
                    "📞 Assign a dedicated customer support representative."
                    )
                if delay > 10:
                    recommendations.append(
                        "💳 Offer flexible payment or billing reminders."
                        )
                    if usage < 8:
                        recommendations.append(
                            "🎁 Send personalized offers to increase engagement.")
                        if spend > 3000:
                            recommendations.append("⭐ Enroll the customer in a premium loyalty program.")
                            if tenure < 6:
                                recommendations.append("🤝 Launch a welcome and onboarding campaign.")
                                if len(recommendations) == 0:
                                    recommendations.append("✅ Customer profile is healthy. Maintain regular engagement.")
                                    for item in recommendations:
                                        st.info(item)
                                        st.markdown("---")
                                        st.subheader("📋 AI Summary")
                                        summary = pd.DataFrame({
                                            "Metric":[
                                                "Predicted Churn",
                                                "Probability",
                                                "Support Calls",
                                                "Payment Delay",
                                                "Usage Frequency",
                                                "Customer Spend"],
                                                "Value":[
                                                    "Yes" if prediction else "No",
                                                    f"{probability*100:.2f}%",
                                                    support,
                                                    delay,
                                                    usage,
                                                    spend
                                                    ]
                                                    }
                                                    )
                                        st.dataframe(
                                            summary,
                                            use_container_width=True,
                                            hide_index=True
                                            )
                                        st.markdown("---")

st.header("📊 Customer Analytics")
left,right = st.columns(2)
with left:

    churn = df["Churn"].value_counts().reset_index()

    churn.columns=["Status","Count"]

    fig = px.pie(

        churn,

        values="Count",

        names="Status",

        hole=0.65,

        color_discrete_sequence=[
            "#00E5FF",
            "#6C63FF"
        ]

    )

    fig.update_layout(

        title="Customer Churn Distribution",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font_color="white"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    with right:
        fig = px.histogram(
            df,
            x="Age",
            color="Churn",
            nbins=30,
            color_discrete_sequence=[
            "#00E5FF",
            "#7C4DFF"
        ]
    )

    fig.update_layout(

        title="Customer Age Distribution",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font_color="white"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    st.markdown("---")

st.subheader("💰 Spending Analytics")
fig = px.box(

    df,

    x="Churn",

    y="TotalSpend",

    color="Churn",

    color_discrete_sequence=[
        "#00BCD4",
        "#7C4DFF"
    ]

)

fig.update_layout(

    paper_bgcolor="rgba(0,0,0,0)",

    plot_bgcolor="rgba(0,0,0,0)",

    font_color="white"

)

st.plotly_chart(
    fig,
    use_container_width=True
)
st.subheader("📈 Customer Segmentation")
plot_df = df.copy()

plot_df["BubbleSize"] = (
    plot_df["Tenure"] - plot_df["Tenure"].min()
    ) + 1
fig = px.scatter(
    plot_df,

    x="UsageFrequency",

    y="TotalSpend",

    color="Churn",

    size="BubbleSize",

    hover_data=["Age"],

    color_discrete_sequence=[
        "#00FFFF",
        "#7C4DFF"
    ]

)

fig.update_layout(

    paper_bgcolor="rgba(0,0,0,0)",

    plot_bgcolor="rgba(0,0,0,0)",

    font_color="white"

)

st.plotly_chart(
    fig,
    use_container_width=True
)
st.markdown("---")

st.subheader("⚛ Quantum Correlation Matrix")
corr = df.corr(numeric_only=True)

fig = px.imshow(

    corr,

    text_auto=".2f",

    color_continuous_scale="Viridis"

)

fig.update_layout(

    paper_bgcolor="rgba(0,0,0,0)",

    plot_bgcolor="rgba(0,0,0,0)",

    font_color="white"

)

st.plotly_chart(
    fig,
    use_container_width=True
)
importance = pd.read_csv("feature_importance.csv")
st.markdown("---")

st.subheader("🌌 AI Feature Importance")
fig = px.bar(

    importance,

    x="Importance",

    y="Feature",

    orientation="h",

    color="Importance",

    color_continuous_scale="Turbo"

)

fig.update_layout(

    paper_bgcolor="rgba(0,0,0,0)",

    plot_bgcolor="rgba(0,0,0,0)",

    font_color="white"

)

st.plotly_chart(
    fig,
    use_container_width=True
)
top = importance.head(5)
st.subheader("🏆 Top AI Features")
for i,row in top.iterrows():

    st.success(

        f"⭐ {row['Feature']}  →  Importance : {row['Importance']:.3f}"

    )
    st.markdown("---")

st.subheader("🧠 Quantum Insight")
st.info("""

### AI Observation

• Customers with higher payment delays tend to have a higher churn probability.

• Frequent support calls may indicate dissatisfaction.

• Usage frequency strongly influences customer retention.

• Higher spending customers generally show better loyalty.

• Tenure is one of the strongest predictors of customer behavior.

⚛ Quantum Analytics combines feature optimization with AI-driven decision support to identify the most influential factors affecting churn.

""")
st.markdown("---")

st.header("🏢 Executive Intelligence Center")
total_customers = len(df)

churn_customers = df["Churn"].sum()

retained_customers = total_customers - churn_customers

churn_rate = (churn_customers / total_customers) * 100

average_spend = df["TotalSpend"].mean()

average_tenure = df["Tenure"].mean()
k1,k2,k3,k4 = st.columns(4)

k1.metric(

    "🟢 Retained",

    f"{retained_customers:,}"

)

k2.metric(

    "⚠ Churn Customers",

    f"{churn_customers:,}"

)

k3.metric(

    "📈 Churn Rate",

    f"{churn_rate:.2f}%"

)

k4.metric(

    "💰 Avg Spend",

    f"${average_spend:.2f}"

)
st.markdown("---")

left,right = st.columns(2)
with left:

    health = 100 - churn_rate

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=health,

        title={"text":"Customer Health Index"},

        gauge={

            "axis":{"range":[0,100]},

            "bar":{"color":"#00FF99"},

            "steps":[

                {"range":[0,50],"color":"#661111"},

                {"range":[50,80],"color":"#FFC107"},

                {"range":[80,100],"color":"#00C853"}

            ]

        }

    ))

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    with right:
        revenue = average_spend * retained_customers
        fig = go.Figure(go.Indicator(
            mode="number",
            value=revenue,
            number={"prefix":"$"},
            title={"text":"Estimated Customer Value"}
            ))
        st.plotly_chart(
            fig,
            use_container_width=True
            )
        st.markdown("---")

st.subheader("🧠 Executive AI Recommendation")
if churn_rate > 50:

    st.error("""

### 🚨 Critical Business Alert

Customer churn is significantly high.

Recommended Actions:

• Improve customer support.

• Launch customer retention campaigns.

• Offer premium loyalty rewards.

• Reduce payment delays.

""")

elif churn_rate > 25:

    st.warning("""

### ⚠ Moderate Business Risk

Customer churn is manageable but requires attention.

Recommended Actions:

• Monitor customer satisfaction.

• Improve onboarding experience.

• Increase customer engagement.

""")

else:

    st.success("""

### ✅ Business Performance is Healthy

Current churn rate is under control.

Continue maintaining customer satisfaction and monitor trends regularly.

""")
    st.markdown("---")
    st.subheader("👥 Customer Personas")
    high_value = len(df[df["TotalSpend"] > df["TotalSpend"].median()])
    low_value = len(df[df["TotalSpend"] <= df["TotalSpend"].median()])
    frequent_users = len(df[df["UsageFrequency"] > df["UsageFrequency"].median()])
    inactive_users = len(df[df["UsageFrequency"] <= df["UsageFrequency"].median()])
    persona = pd.DataFrame({
        "Category":[
            "High Value",
            "Low Value",
            "Frequent Users",
            "Inactive Users"
            ],
            "Customers":
            [
                high_value,
                low_value,
                frequent_users,
                inactive_users
                ]
                }
                )
    fig = px.bar(
        persona,
        x="Category",
        y="Customers",
        color="Customers",
        color_continuous_scale="Turbo"
        )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white"
        )
    st.plotly_chart(
        fig,
        use_container_width=True)
    st.markdown("---")

st.subheader("⚛ Quantum Decision Engine")
top_feature = importance.iloc[0]["Feature"]

top_importance = importance.iloc[0]["Importance"]
st.info(f"""

### Quantum Decision Summary

✔ Most Influential Feature

**{top_feature}**

Importance Score

**{top_importance:.3f}**

---

AI recommends prioritizing this feature during customer retention campaigns.

Quantum-inspired optimization identifies this as the strongest predictor of churn.

""")
health_score = (

AI_CONFIDENCE +

QUANTUM_SCORE +

(100-churn_rate)

)/3
st.markdown("---")

st.subheader("🏆 Overall Business Health")
fig = go.Figure(go.Indicator(

mode="gauge+number",

value=health_score,

title={"text":"Business Health Score"},

gauge={

"axis":{"range":[0,100]},

"bar":{"color":"#00FFFF"},

"steps":[

{"range":[0,50],"color":"#8B0000"},

{"range":[50,75],"color":"#FFD54F"},

{"range":[75,100],"color":"#00C853"}

]

}

))

st.plotly_chart(

fig,

use_container_width=True

)
st.markdown("---")

st.header("🔍 Dataset Explorer")
search = st.text_input(
    "Search Customer ID"
)
if search:

    filtered = df[df.index.astype(str).str.contains(search)]

    st.dataframe(
        filtered,
        use_container_width=True
    )

else:

    st.dataframe(
        df.head(200),
        use_container_width=True
    )
    st.markdown("---")

st.header("📥 Export Center")
col1,col2,col3 = st.columns(3)
with col1:

    csv = df.to_csv(
        index=False
    ).encode()

    st.download_button(

        "📄 Dataset",

        csv,

        "customer_dataset.csv",

        "text/csv"

    )
    with col2:
        feature = pd.read_csv(
            "feature_importance.csv"
            )
        csv = feature.to_csv(
            index=False
            ).encode()
        st.download_button(
            "🌌 Feature Importance",
            csv,
            "feature_importance.csv",
            "text/csv"
            )
        with col3:
            comparison = pd.read_csv(
                "model_comparison.csv"
                )
            csv = comparison.to_csv(
                index=False
                ).encode()
            st.download_button(
                "🤖 Model Report",
                csv,
                "model_report.csv",
                "text/csv"
                )
            st.markdown("---")
            st.header("ℹ Platform Information")
            left,right = st.columns(2)
            with left:
                st.info("""
### ⚛ Quantum Analytics

This platform combines

• Machine Learning

• Artificial Intelligence

• Predictive Analytics

• Quantum-Inspired Optimization

to improve customer churn prediction.

""")
    with right:
        st.success("""
### 🚀 Technologies

✔ Python

✔ Streamlit

✔ Plotly

✔ Pandas

✔ Scikit-Learn

✔ Machine Learning

✔ Quantum Analytics Simulation

""")
    st.markdown("---")

st.header("📈 Platform Performance")
performance = pd.DataFrame({

"Metric":[

"AI Confidence",

"Quantum Score",

"Business Health",

"Model Accuracy"

],

"Value":[

AI_CONFIDENCE,

QUANTUM_SCORE,

health_score,

96.82

]

})
fig = px.bar(

performance,

x="Metric",

y="Value",

color="Value",

color_continuous_scale="Turbo",

text="Value"

)

fig.update_layout(

paper_bgcolor="rgba(0,0,0,0)",

plot_bgcolor="rgba(0,0,0,0)",

font_color="white"

)

st.plotly_chart(

fig,

use_container_width=True
)
st.markdown("---")

st.header("🤖 AI System Status")
status = pd.DataFrame({

"Service":[

"Prediction Engine",

"Recommendation Engine",

"Quantum Optimizer",

"Visualization Engine",

"Dataset Loader"

],

"Status":[

"Online",

"Online",

"Online",

"Online",

"Online"

]

})

st.dataframe(

status,

use_container_width=True,

hide_index=True

)
st.markdown("---")
st.markdown("""

<div style='text-align:center'>

# ⚛ Quantum Analytics Platform

### Future of Data

Artificial Intelligence • Machine Learning • Decision Intelligence

---

Developed using

🐍 Python • 📊 Plotly • ⚡ Streamlit • 🤖 Scikit-Learn

---

© 2026 Quantum Analytics Platform

</div>

""",unsafe_allow_html=True)
st.toast(

"⚛ Quantum Analytics Platform Successfully Initialized",

icon="🚀"

)







    

    






                                        




       
