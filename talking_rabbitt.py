import streamlit as st
import pandas as pd

st.title("🐇 Talking Rabbitt — Talk to Your Data")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.write("### Data Preview")
    st.dataframe(df)

    question = st.text_input("Ask a question about your data:")

    if question:
        q = question.lower()

        # ---- Smart Responses ----
        if "highest" in q and "revenue" in q:
            idx = df['Revenue'].idxmax()
            region = df.loc[idx, 'Region']
            value = df.loc[idx, 'Revenue']
            st.success(f"🏆 {region} region had the highest revenue: {value}")

        elif "lowest" in q and "revenue" in q:
            idx = df['Revenue'].idxmin()
            region = df.loc[idx, 'Region']
            value = df.loc[idx, 'Revenue']
            st.success(f"📉 {region} region had the lowest revenue: {value}")

        elif "total" in q and "revenue" in q:
            total = df['Revenue'].sum()
            st.success(f"💰 Total revenue is: {total}")

        elif "average" in q and "revenue" in q:
            avg = df['Revenue'].mean()
            st.success(f"📊 Average revenue is: {round(avg,2)}")

        else:
            st.info("🤖 Try asking about highest, lowest, total, or average revenue.")

        # ---- Visualization ----
        st.write("### 📊 Revenue by Region")

        chart_data = df.groupby("Region")["Revenue"].sum()
        st.bar_chart(chart_data)