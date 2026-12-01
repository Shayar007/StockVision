import streamlit as st
import pandas as pd
import joblib

from data import download_stock_data
from features import create_features
from model import train_model
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

st.set_page_config(
    page_title="StockVision | SVM Analytics",
    page_icon="📈",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}
[data-testid="stMetric"] {
    background: #151f32;
    padding: 18px;
    border: 1px solid #26354d;
    border-radius: 12px;
}
h1, h2, h3 {
    color: #f8fafc;
}
</style>
""", unsafe_allow_html=True)


@st.cache(ttl=3600)
def get_stock_data(ticker):
    return download_stock_data(ticker)


@st.cache(allow_output_mutation=True)
def build_model(ticker):
    data = get_stock_data(ticker)
    X, y = create_features(data)

    valid = y.notna()
    X_labeled = X.loc[valid]
    y_labeled = y.loc[valid].astype(int)

    split = int(len(X_labeled) * 0.80)

    X_train = X_labeled.iloc[:split]
    X_test = X_labeled.iloc[split:]
    y_train = y_labeled.iloc[:split]
    y_test = y_labeled.iloc[split:]

    model = train_model(X_train, y_train)
    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    matrix = confusion_matrix(y_test, predictions)
    report = classification_report(
        y_test, predictions, output_dict=True, zero_division=0
    )

    final_model = train_model(X_labeled, y_labeled)
    latest_prediction = final_model.predict(X.iloc[[-1]])[0]

    return (
        data, X, model, accuracy, matrix,
        report, latest_prediction, len(X_train), len(X_test)
    )


st.title("📈 StockVision")
st.caption("AI-Powered Stock Market Direction Prediction using Support Vector Machines")

st.sidebar.title("⚙️ Dashboard Settings")

ticker = st.sidebar.selectbox(
    "Select Stock",
    ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ITC.NS"]
)

st.sidebar.info(
    "Data source: Yahoo Finance\n\n"
    "Algorithm: Support Vector Machine (RBF Kernel)\n\n"
    "Train-test split: 80:20 chronological"
)

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.experimental_rerun()

try:
    with st.spinner("Downloading market data and training SVM model..."):
        (
            data, X, model, accuracy, matrix,
            report, prediction, train_count, test_count
        ) = build_model(ticker)

    latest = data.iloc[-1]
    previous = data.iloc[-2]
    change = latest["Close"] - previous["Close"]
    change_pct = (change / previous["Close"]) * 100

    st.subheader(f"{ticker} Market Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Latest Closing Price",
        f"₹{latest['Close']:,.2f}",
        f"{change_pct:+.2f}%"
    )

    c2.metric("Day High", f"₹{latest['High']:,.2f}")
    c3.metric("Day Low", f"₹{latest['Low']:,.2f}")
    c4.metric("Trading Volume", f"{latest['Volume']:,.0f}")

    st.markdown("---")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("📊 Historical Stock Price")
        period = st.selectbox(
            "Chart period",
            ["1 Month", "3 Months", "6 Months", "1 Year", "5 Years"],
            index=3
        )

        days = {
            "1 Month": 22,
            "3 Months": 66,
            "6 Months": 132,
            "1 Year": 252,
            "5 Years": 1260
        }

        chart_data = data.tail(days[period])
        st.line_chart(chart_data[["Close"]], height=350)

    with right:
        st.subheader("🤖 SVM Prediction")

        if prediction == 1:
            st.success("Predicted Direction: UP 📈")
        else:
            st.error("Predicted Direction: DOWN 📉")

        st.metric("Model Accuracy", f"{accuracy * 100:.2f}%")
        st.write("Training records:", train_count)
        st.write("Testing records:", test_count)

        st.caption(
            "Prediction is an experimental model output, "
            "not a guaranteed market forecast."
        )

    st.markdown("---")

    st.subheader("🧠 Model Performance")

    p1, p2 = st.columns(2)

    with p1:
        st.markdown("**Confusion Matrix**")
        matrix_df = pd.DataFrame(
            matrix,
            index=["Actual DOWN", "Actual UP"],
            columns=["Predicted DOWN", "Predicted UP"]
        )
        st.dataframe(matrix_df)

    with p2:
        st.markdown("**Classification Report**")
        report_df = pd.DataFrame(report).transpose()
        st.dataframe(report_df.round(3))

    st.markdown("---")

    st.subheader("📉 Technical Indicators")

    latest_features = X.iloc[-1]

    f1, f2, f3, f4 = st.columns(4)

    f1.metric("Daily Return", f"{latest_features['Return'] * 100:.2f}%")
    f2.metric("5-Day MA Difference", f"{latest_features['MA5'] * 100:.2f}%")
    f3.metric("10-Day MA Difference", f"{latest_features['MA10'] * 100:.2f}%")
    f4.metric("5-Day Volatility", f"{latest_features['Volatility'] * 100:.2f}%")

    st.markdown("---")

    st.subheader("📋 Historical Market Data")
    st.dataframe(
        data.sort_index(ascending=False).head(20),
        
    )

    csv = data.to_csv().encode("utf-8")

    st.download_button(
        "⬇️ Download Historical Data",
        data=csv,
        file_name=f"{ticker}_historical_data.csv",
        mime="text/csv"
    )

    st.caption("StockVision | Machine Learning Project | Built with Python, Streamlit and Scikit-learn")

except Exception as e:
    st.error(f"Dashboard could not be loaded: {e}")
    st.info("Check your internet connection and try refreshing the dashboard.")





