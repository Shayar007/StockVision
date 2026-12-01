# 📈 StockVision

### AI-Powered Stock Market Direction Prediction Using Machine Learning

\<p align="center">   \<strong>An interactive machine learning application that analyzes historical stock market data and predicts the next trading day's market direction.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Machine%20Learning-SVM-orange](https://img.shields.io/badge/Machine%20Learning-SVM-orange)" />   \<img src="[https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Data-Yahoo%20Finance-6001D2](https://img.shields.io/badge/Data-Yahoo%20Finance-6001D2)" />   \<img src="[https://img.shields.io/badge/Status-Experimental-success](https://img.shields.io/badge/Status-Experimental-success)" /> \</p>

\<p align="center">   \<a href="#overview">Overview\</a> •   \<a href="#features">Features\</a> •   \<a href="#machine-learning-workflow">ML Workflow\</a> •   \<a href="#results">Results\</a> •   \<a href="#installation-and-setup">Installation\</a> \</p>

---

## 🚀 Overview

**StockVision** is a Python-based machine learning project that predicts the next trading day's stock price direction — **UP or DOWN** — using historical market data and technical indicators.

The application uses a **Support Vector Machine (SVM) with an RBF (Radial Basis Function) kernel** to identify patterns in historical stock prices and trading volumes.

It combines financial data collection, feature engineering, data preprocessing, supervised machine learning, model evaluation, and interactive visualization into one application.

Historical market data is retrieved from Yahoo Finance using the `yfinance` library, while the Streamlit dashboard provides an interactive interface to explore stock performance, model predictions, technical indicators, and evaluation metrics.

### 🎯 Project Objectives

- Apply supervised machine learning to stock market direction classification.
- Explore historical price and volume patterns through feature engineering.
- Implement an SVM classifier using Scikit-learn.
- Evaluate model performance using a chronological train-test split.
- Develop an interactive dashboard using Streamlit.
- Present machine learning predictions and financial data in an accessible interface.

---

## 🖥️ Dashboard Preview

\<p align="center">
&#x20; \<img src="assets/dashboard.png" alt="StockVision Dashboard Preview" width="100%" />
\</p>

\<p align="center">
&#x20; \<em>StockVision interactive dashboard displaying market information, historical prices, model predictions, and evaluation metrics.\</em>
\</p>

> **Note:** Add your actual dashboard screenshot at `assets/dashboard.png` to display the preview above.

---

## ✨ Features

| Feature                      | Description                                                          |
| ---------------------------- | -------------------------------------------------------------------- |
| 📊 Market Overview           | Displays latest closing price, day high, day low, and trading volume |
| 📈 Historical Price Analysis | Visualizes historical stock price movements                          |
| 🤖 ML-Based Prediction       | Predicts the next trading day's direction as UP or DOWN              |
| 🧠 Model Evaluation          | Displays accuracy, confusion matrix, precision, recall, and F1-score |
| 📉 Technical Indicators      | Calculates moving averages, daily returns, and volatility            |
| 🔄 Multiple Stocks           | Supports five NSE-listed stocks                                      |
| 📥 Data Export               | Allows users to download historical market data as CSV               |
| 🌐 Interactive Dashboard     | Provides an easy-to-use interface powered by Streamlit               |

### Supported Stocks

| Stock Symbol  | Company                   |
| ------------- | ------------------------- |
| `RELIANCE.NS` | Reliance Industries       |
| `TCS.NS`      | Tata Consultancy Services |
| `INFY.NS`     | Infosys                   |
| `HDFCBANK.NS` | HDFC Bank                 |
| `ITC.NS`      | ITC Limited               |

---

## 🛠️ Technology Stack

| Technology       | Purpose                                |
| ---------------- | -------------------------------------- |
| Python           | Core programming language              |
| Pandas           | Data manipulation and analysis         |
| NumPy            | Numerical computations                 |
| yfinance         | Historical stock market data retrieval |
| Scikit-learn     | Machine learning and model evaluation  |
| SVM (RBF Kernel) | Stock direction classification         |
| StandardScaler   | Feature normalization                  |
| Matplotlib       | Data visualization                     |
| Seaborn          | Statistical visualization              |
| Streamlit        | Interactive web dashboard              |

---

## ⚙️ Machine Learning Workflow

StockVision follows an end-to-end supervised machine learning pipeline.

```text
              Yahoo Finance
                    |
                    v
          Historical OHLCV Data
                    |
                    v
             Data Cleaning
                    |
                    v
          Feature Engineering
                    |
                    v
          Target Variable Creation
                    |
                    v
       Chronological Train-Test Split
                  80:20
                    |
                    v
             Feature Scaling
                    |
                    v
          SVM Classifier (RBF)
                    |
                    v
             Model Evaluation
                    |
                    v
        Next Trading Day Prediction
                    |
                    v
          Streamlit Dashboard
```

### 1. Data Collection

Historical stock market data is retrieved from Yahoo Finance using `yfinance`.

The dataset includes:

- Open
- High
- Low
- Close
- Volume

### 2. Data Preprocessing

The collected data is prepared for machine learning by handling missing values and organizing historical observations.

### 3. Feature Engineering

StockVision generates technical indicators from historical market data.

| Feature       | Description                                   |
| ------------- | --------------------------------------------- |
| Daily Return  | Daily percentage change in closing price      |
| MA5           | Five-day moving average                       |
| MA10          | Ten-day moving average                        |
| Volatility    | Five-day rolling volatility                   |
| High-Low      | Difference between daily high and low         |
| Open-Close    | Difference between opening and closing prices |
| Volume Change | Change in trading volume                      |

These features help represent historical price movements and trading activity.

### 4. Target Variable Creation

The model performs a binary classification task.

The target represents the next trading day's price direction:

- **UP (1):** Next closing price is higher than the current closing price.
- **DOWN (0):** Next closing price is lower than or equal to the current closing price.

### 5. Train-Test Split

The dataset is divided chronologically to preserve the time-series order.

| Dataset       | Proportion |
| ------------- | ---------: |
| Training Data |        80% |
| Testing Data  |        20% |

A chronological split is used instead of random shuffling to evaluate the model on later observations.

### 6. Feature Scaling

`StandardScaler` is used to normalize input features before training the SVM classifier.

### 7. Model Training

StockVision uses a Scikit-learn Pipeline containing:

1. `StandardScaler` for feature normalization.
2. `SVC` with an RBF kernel for classification.

The RBF kernel helps the model learn nonlinear relationships between the input features and the target variable.

### 8. Model Evaluation

The trained model is evaluated using:

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1-score

### 9. Prediction

After training and evaluation, the model generates a prediction for the next trading day's market direction.

---

## 📊 Model Results

**Sample Execution: RELIANCE.NS**

| Evaluation Metric  | Result |
| ------------------ | -----: |
| Training Records   |    979 |
| Testing Records    |    245 |
| Test Accuracy      | 54.69% |
| Example Prediction |     UP |

### Confusion Matrix

The model also generates a confusion matrix to examine correct and incorrect classification outcomes.

### Performance Interpretation

The sample test accuracy of **54.69%** indicates modest predictive performance.

This demonstrates the implementation of a complete machine learning pipeline, but it does not establish a reliable trading strategy.

> Results may vary depending on the selected stock, downloaded market data, and execution date.

---

## 📁 Project Structure

```text
StockVision/
│
├── app.py                  # Streamlit dashboard
├── data.py                 # Yahoo Finance data collection
├── features.py             # Technical feature engineering
├── model.py                # SVM model implementation
├── main.py                 # End-to-end ML pipeline
├── test_data.py            # Data download testing
│
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files
├── assets/
│   └── dashboard.png       # Dashboard screenshot (optional)
│
└── README.md               # Project documentation
```

---

## 💻 Installation and Setup

Follow these steps to run StockVision locally.

### Prerequisites

Make sure the following are installed:

- Python 3.9 or above
- Git
- Internet connection

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shayar007/StockVision.git
```

Navigate to the project directory:

```bash
cd StockVision
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Machine Learning Pipeline

```bash
python main.py
```

This executes the data collection, feature engineering, model training, evaluation, and prediction pipeline.

### Step 5: Launch the Dashboard

```bash
streamlit run app.py
```

Open the following URL in your browser:

```text
http://localhost:8501
```

---

## 📦 Dependencies

The main libraries used in this project are:

```text
yfinance
pandas
numpy
matplotlib
seaborn
scikit-learn
streamlit
```

All project dependencies are listed in `requirements.txt`.

---

## 🔮 Future Improvements

Potential enhancements to extend StockVision include:

- [ ] Compare SVM with Random Forest, XGBoost, and other classifiers.
- [ ] Perform hyperparameter tuning using GridSearchCV or RandomizedSearchCV.
- [ ] Implement time-series cross-validation.
- [ ] Explore additional technical indicators.
- [ ] Add more NSE-listed stocks.
- [ ] Introduce historical strategy backtesting with transaction costs.
- [ ] Compare model performance across multiple stocks.
- [ ] Deploy the dashboard to a cloud platform.
- [ ] Improve model evaluation and prediction reliability.

---

## ⚠️ Limitations and Disclaimer

StockVision is an educational and experimental machine learning project.

- Stock market movements are influenced by many unpredictable factors.
- Historical price patterns do not guarantee future performance.
- The current model has modest predictive accuracy.
- Predictions should not be treated as financial advice or investment recommendations.

**Do not use StockVision as the sole basis for real-world investment decisions.**

---

## 👨‍💻 Author

**Ayush Trivedi**

- GitHub: [@Shayar007](https://github.com/Shayar007)
- Project: [StockVision Repository](https://github.com/Shayar007/StockVision)

---

\<p align="center">
&#x20; \<strong>StockVision\</strong>
&#x20; \<br />
&#x20; Turning Historical Market Data into Machine Learning Insights.
\</p>

\<p align="center">
&#x20; ⭐ If you find this project interesting, consider giving it a star!
\</p>
