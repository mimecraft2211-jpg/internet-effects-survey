import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Effects of Internet on Teens",
    page_icon="🌐",
    layout="wide"
)

# ------------------ CYBER THEME ------------------
st.markdown("""
<style>
body {
    background-color: #0f172a;
    color: #e5e7eb;
}
h1, h2, h3 {
    color: #38bdf8;
}
</style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.title("🌐 Effects of Internet on a Teen’s Life")
st.subheader("A Comprehensive Survey Report")

st.image(
    "https://images.unsplash.com/photo-1518770660439-4636190af475",
    use_container_width=True
)

# ------------------ INTRODUCTION ------------------
st.header("📘 Introduction")
st.write("""
The internet plays a vital role in teenagers' lives today. While it offers
educational benefits, communication, and entertainment, excessive use can lead
to academic distraction, sleep problems, mental stress, and cyber risks.
""")

# ------------------ OBJECTIVES ------------------
st.header("🎯 Objectives of the Study")
st.markdown("""
- Analyze daily internet usage  
- Identify purposes of internet usage  
- Study academic and sleep impact  
- Understand social media pressure  
- Evaluate overall effects on teen life  
""")

# ------------------ DATA SECTION ------------------
st.header("📊 Survey Data Analysis")

# 5.1 Daily Internet Usage
usage_data = pd.DataFrame({
    "Usage Time": ["< 1 hour", "1–3 hours", "3–5 hours", "> 5 hours"],
    "Respondents": [1, 9, 10, 11]
})

fig1 = px.bar(
    usage_data,
    x="Usage Time",
    y="Respondents",
    color="Usage Time",
    title="Daily Internet Usage Among Teenagers",
    color_discrete_sequence=px.colors.sequential.Blues
)

st.plotly_chart(fig1, use_container_width=True)

st.info("🔎 Most teenagers spend more than 3 hours daily on the internet.")

# ------------------ PURPOSE OF INTERNET ------------------
purpose_data = pd.DataFrame({
    "Purpose": ["Social Media", "Entertainment", "Studying", "Communication"],
    "Percentage": [81, 74, 61, 58]
})

fig2 = px.pie(
    purpose_data,
    names="Purpose",
    values="Percentage",
    title="Purpose of Internet Usage",
    color_discrete_sequence=px.colors.sequential.Plasma
)

st.plotly_chart(fig2, use_container_width=True)

# ------------------ DISTRACTION ------------------
distraction_data = pd.DataFrame({
    "Response": ["Always", "Often", "Sometimes", "Rarely", "Never"],
    "Percentage": [23, 32, 29, 10, 6]
})

fig3 = px.bar(
    distraction_data,
    x="Response",
    y="Percentage",
    title="Distraction from Studies Due to Internet",
    color="Response",
    color_discrete_sequence=px.colors.sequential.Viridis
)

st.plotly_chart(fig3, use_container_width=True)

# ------------------ SLEEP IMPACT ------------------
sleep_data = pd.DataFrame({
    "Effect": ["Yes, a lot", "Yes, a little", "No"],
    "Percentage": [29, 45, 26]
})

fig4 = px.pie(
    sleep_data,
    names="Effect",
    values="Percentage",
    title="Effect of Internet on Sleep Schedule",
    color_discrete_sequence=px.colors.sequential.RdBu
)

st.plotly_chart(fig4, use_container_width=True)

# ------------------ FINDINGS ------------------
st.header("📌 Major Findings")
st.success("""
✔ High daily internet usage  
✔ Social media dominates usage  
✔ Academic distraction is common  
✔ Communication improved  
✔ Sleep schedules affected  
✔ Internet supports learning if used wisely  
""")

# ------------------ CONCLUSION ------------------
st.header("📕 Conclusion")
st.write("""
The internet has both positive and negative effects on teenagers.
Balanced and responsible usage is essential to maximize benefits
while minimizing risks.
""")

# ------------------ RECOMMENDATIONS ------------------
st.header("✅ Recommendations")
st.markdown("""
- Set daily internet limits  
- Prioritize educational content  
- Encourage offline activities  
- Promote digital well-being awareness  
""")

st.image(
    "https://images.unsplash.com/photo-1516321318423-f06f85e504b3",
    use_container_width=True
)

st.markdown("### 🚀 End of Survey Report")
