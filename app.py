import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------- App Title ----------
st.title("🛌 Sleep Pattern Tracker")

st.write(
    "Upload your sleep data CSV file to analyze sleep patterns. "
    "You can also download a sample CSV file."
)

# ---------- Step 0: Sample CSV Download ----------
sample_data = pd.DataFrame({
    "Date": ["2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04"],
    "Sleep_Hours": [7.5, 6.0, 8.0, 5.5]
})

sample_csv = sample_data.to_csv(index=False)

st.download_button(
    label="⬇️ Download Sample CSV",
    data=sample_csv,
    file_name="sample_sleep_data.csv",
    mime="text/csv"
)

# ---------- Step 1: Upload CSV ----------
uploaded_file = st.file_uploader(
    "Upload your sleep CSV file",
    type=["csv"]
)

# ---------- Step 2: Validate & Process ----------
if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        # Validation check
        required_columns = {"Date", "Sleep_Hours"}
        if not required_columns.issubset(df.columns):
            st.error("CSV must contain 'Date' and 'Sleep_Hours' columns.")
        else:
            # Convert Date column
            df["Date"] = pd.to_datetime(df["Date"])

            # ---------- Step 3: Analysis ----------
            avg_sleep = df["Sleep_Hours"].mean()
            st.metric("Average Sleep Hours", round(avg_sleep, 2))

            # ---------- Step 4: Visualization ----------
            st.subheader("📈 Sleep Trend Over Time")

            plt.figure()
            sns.lineplot(x="Date", y="Sleep_Hours", data=df)
            plt.xlabel("Date")
            plt.ylabel("Sleep Hours")
            st.pyplot(plt)

            # ---------- Step 5: Display Data ----------
            st.subheader("📋 Uploaded Sleep Data")
            st.dataframe(df)

    except Exception as e:
        st.error("Error reading the CSV file. Please upload a valid CSV.")