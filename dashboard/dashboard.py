import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ======================================================
# PAGE CONFIG
# ======================================================

st.set_page_config(
    page_title="LogPulse AI Enterprise",
    page_icon="🚀",
    layout="wide"
)

# ======================================================
# CUSTOM CSS
# ======================================================

st.markdown("""
<style>

body{
    background:#0f172a;
}

.main{
    background:#0f172a;
}

h1,h2,h3,h4{
    color:white;
}

.metric-container{
    background:#1e293b;
    padding:15px;
    border-radius:15px;
}

.block-container{
    padding-top:2rem;
}

footer{
visibility:hidden;
}

</style>
""",unsafe_allow_html=True)

# ======================================================
# TITLE
# ======================================================

st.title("🚀 LogPulse AI Enterprise")

st.caption("Real-Time Machine Learning Log Monitoring & Anomaly Detection System")

left,right=st.columns([8,2])

with left:
    st.success("🟢 LIVE")

with right:
    st.info(datetime.now().strftime("%d-%m-%Y %I:%M %p"))

st.divider()

# ======================================================
# DATABASE
# ======================================================

conn=sqlite3.connect("database/logpulse.db")

events=pd.read_sql_query(
    "SELECT * FROM events",
    conn
)

predictions=pd.read_sql_query(
    "SELECT * FROM predictions",
    conn
)

if events.empty:

    st.warning("No Events Found")

    st.stop()

if predictions.empty:

    st.warning("No Predictions Found")

    st.stop()

df=events.merge(
    predictions,
    left_on="id",
    right_on="event_id"
)

# ======================================================
# KPI VALUES
# ======================================================

total_events=len(df)

normal=len(df[
    df["prediction"]=="✅ NORMAL"
])

anomaly=len(df[
    df["prediction"]!="✅ NORMAL"
])

critical=len(df[
    df["severity"]=="CRITICAL"
])

avg_score=round(
    df["score"].mean(),
    4
)

avg_latency=round(
    df["processing_ms"].mean(),
    2
)

# ======================================================
# KPI CARDS
# ======================================================

a,b,c,d,e,f=st.columns(6)

a.metric(
    "📦 Events",
    total_events
)

b.metric(
    "🟢 Normal",
    normal
)

c.metric(
    "🚨 Anomalies",
    anomaly
)

d.metric(
    "🔴 Critical",
    critical
)

e.metric(
    "📊 Avg Score",
    avg_score
)

f.metric(
    "⚡ Avg Latency",
    f"{avg_latency} ms"
)

st.divider()

# ======================================================
# TIMELINE
# ======================================================

left,right=st.columns(2)

with left:

    st.subheader("📈 Event Timeline")

    timeline=df.groupby(
        "timestamp"
    ).size().reset_index(name="Events")

    fig=px.line(
        timeline,
        x="timestamp",
        y="Events",
        markers=True
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("🥧 Event Distribution")

    pie=px.pie(
        df,
        names="event",
        hole=.5
    )

    pie.update_layout(
        template="plotly_dark",
        height=420,
        paper_bgcolor="#0f172a"
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

st.divider()

# ======================================================
# SEVERITY + BOT ACTIVITY
# ======================================================

left,right=st.columns(2)

with left:

    st.subheader("🚦 Severity Distribution")

    sev=df["severity"].value_counts().reset_index()

    sev.columns=[
        "Severity",
        "Count"
    ]

    fig=px.bar(
        sev,
        x="Severity",
        y="Count",
        text="Count"
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("🤖 Bot vs Human")

    bots=df["actor"].str.contains(
        "bot",
        case=False,
        na=False
    ).sum()

    humans=len(df)-bots

    bot_df=pd.DataFrame({

        "Type":["Bot","Human"],

        "Count":[bots,humans]

    })

    fig=px.pie(
        bot_df,
        names="Type",
        values="Count",
        hole=.5
    )

    fig.update_layout(
        template="plotly_dark",
        height=420,
        paper_bgcolor="#0f172a"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()

# ======================================================
# TOP REPOSITORIES
# ======================================================

left,right=st.columns(2)

with left:

    st.subheader("🔥 Top Active Repositories")

    repo=df["repository"].value_counts().head(10).reset_index()

    repo.columns=[
        "Repository",
        "Events"
    ]

    fig=px.bar(
        repo,
        x="Events",
        y="Repository",
        orientation="h"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("📅 Events Per Hour")

    hours=pd.to_datetime(
        df["timestamp"]
    ).dt.hour

    hour_df=hours.value_counts().sort_index().reset_index()

    hour_df.columns=[
        "Hour",
        "Events"
    ]

    fig=px.bar(
        hour_df,
        x="Hour",
        y="Events"
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

st.divider()
# ==========================================================
# AI INSIGHTS
# ==========================================================

st.subheader("🧠 AI Insights")

most_event = df["event"].mode()[0]

most_repo = df["repository"].mode()[0]

bot_percentage = round(
    (df["actor"].str.contains("bot", case=False).sum() / len(df)) * 100,
    2
)

if anomaly == 0:
    health = "🟢 Excellent"
elif anomaly < total_events * 0.05:
    health = "🟡 Stable"
elif anomaly < total_events * 0.15:
    health = "🟠 Warning"
else:
    health = "🔴 Critical"

left, right = st.columns(2)

with left:

    st.success(f"""
### 📈 Key Observations

• Most Common Event : **{most_event}**

• Most Active Repository :

**{most_repo}**

• Bot Activity :

**{bot_percentage}%**

• Total Processed Events :

**{total_events}**
""")

with right:

    st.info(f"""
### ❤️ Overall System Health

Status :

{health}

Average ML Score :

**{avg_score}**

Average Processing Time :

**{avg_latency} ms**
""")

st.divider()

# ==========================================================
# PERFORMANCE METRICS
# ==========================================================

st.subheader("⚡ Performance Metrics")

c1, c2, c3 = st.columns(3)

accuracy = round((normal / total_events) * 100, 2)

anomaly_rate = round((anomaly / total_events) * 100, 2)

c1.metric(
    "Prediction Accuracy",
    f"{accuracy}%"
)

c2.metric(
    "Anomaly Rate",
    f"{anomaly_rate}%"
)

c3.metric(
    "Average Latency",
    f"{avg_latency} ms"
)

st.divider()

# ==========================================================
# SYSTEM HEALTH GAUGE
# ==========================================================

st.subheader("❤️ Overall System Health")

health_score = max(0, 100 - anomaly_rate)

gauge = go.Figure(go.Indicator(

    mode="gauge+number",

    value=health_score,

    title={'text':"Health Score"},

    gauge={

        'axis':{'range':[0,100]},

        'bar':{'color':'limegreen'},

        'steps':[

            {'range':[0,50],'color':'#5b1111'},

            {'range':[50,80],'color':'#886600'},

            {'range':[80,100],'color':'#114422'}

        ]

    }

))

gauge.update_layout(

    template="plotly_dark",

    height=350,

    paper_bgcolor="#0f172a"

)

st.plotly_chart(

    gauge,

    use_container_width=True

)

st.divider()

# ==========================================================
# LATEST ALERTS
# ==========================================================

st.subheader("🚨 Latest Alerts")

alerts = df[
    df["prediction"] != "✅ NORMAL"
]

if alerts.empty:

    st.success("🎉 No Active Alerts Found")

else:

    st.dataframe(

        alerts[
            [
                "timestamp",
                "repository",
                "event",
                "severity",
                "prediction"
            ]
        ].sort_values(
            "timestamp",
            ascending=False
        ),

        use_container_width=True,

        height=250

    )

st.divider()

# ==========================================================
# RECENT EVENTS
# ==========================================================

st.subheader("📋 Recent Processed Events")

table = df[
    [
        "timestamp",
        "repository",
        "actor",
        "event",
        "prediction",
        "severity",
        "score",
        "processing_ms"
    ]
]

st.dataframe(

    table.sort_values(

        "timestamp",

        ascending=False

    ),

    use_container_width=True,

    height=500

)

st.divider()

# ==========================================================
# DOWNLOAD REPORT
# ==========================================================

csv = table.to_csv(index=False)

st.download_button(

    "⬇ Download CSV Report",

    csv,

    file_name="LogPulse_Report.csv",

    mime="text/csv"

)

st.divider()

# ==========================================================
# PROJECT SUMMARY
# ==========================================================

st.subheader("📘 Project Summary")

st.markdown("""

### 🚀 LogPulse AI Enterprise

A Near Real-Time Machine Learning based Log Monitoring and
Anomaly Detection Platform.

### 🎯 Data Source

GitHub Events API

### 🤖 Machine Learning

Isolation Forest

### 📊 Feature Extraction

TF-IDF Vectorization

### 💾 Database

SQLite

### 💻 Dashboard

Streamlit + Plotly

### ⚡ Main Objective

Collect live events, detect abnormal patterns using
Machine Learning and visualize the results
through an interactive dashboard.

""")

st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("""

---

<center>

## 🚀 LogPulse AI Enterprise

Near Real-Time Machine Learning Log Monitoring Platform

Developed using

**Python • Streamlit • SQLite • Plotly • Scikit-Learn**

Version 2.0

</center>

""", unsafe_allow_html=True)

conn.close()