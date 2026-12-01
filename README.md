# 📈 StockVision

### AI-Powered Stock Market Direction Prediction using Machine Learning

\<p align="center">   \<strong>Predicting market direction using Support Vector Machines and technical indicators.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.9+-blue?logo=python\&logoColor=white)" />   \<img src="[https://img.shields.io/badge/Machine%20Learning-SVM-orange](https://img.shields.io/badge/Machine%20Learning-SVM-orange)" />   \<img src="[https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit](https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit)" />   \<img src="[https://img.shields.io/badge/Data-Yahoo%20Finance-purple](https://img.shields.io/badge/Data-Yahoo%20Finance-purple)" />   \<img src="[https://img.shields.io/badge/Status-Prototype-success](https://img.shields.io/badge/Status-Prototype-success)" /> \</p>

---

## 🚀 Overview

**StockVision** is an interactive machine learning application designed to analyze historical stock market data and predict the next trading day's price direction — **UP or DOWN**.

The project combines financial data retrieval, technical indicator engineering, machine learning, and interactive visualization into a single dashboard.

It uses a **Support Vector Machine (SVM) with an RBF kernel** to classify stock market direction based on historical price and volume patterns.

The application retrieves market data from Yahoo Finance and provides users with an interactive interface to explore stock performance, model predictions, technical indicators, and classification results.

## 🖥️ Dashboard Preview

\<!-- Add your dashboard screenshot at assets/dashboard.png -->

\<p align="center">   \<img src="assets/dashboard.png" alt="StockVision Interactive Dashboard" width="100%" /> \</p>

*Interactive dashboard showing stock market overview, historical prices, SVM predictions, and model evaluation.*

## ✨ Key Features

| Feature                 | Description                                                |
| ----------------------- | ---------------------------------------------------------- |
| 📊 Market Overview      | Latest closing price, day high, day low and trading volume |
| 📈 Historical Analysis  | Interactive stock price visualization                      |
| 🤖 ML Prediction        | UP/DOWN classification using SVM                           |
| 🧠 Model Evaluation     | Accuracy, confusion matrix and classification report       |
| 📉 Technical Indicators | Returns, moving averages and volatility                    |
| 🔄 Multiple Stocks      | Supports five NSE-listed stocks                            |
| 📥 Data Export          | Download historical market data as CSV                     |

### Supported Stocks

- RELIANCE.NS — Reliance Industries
- TCS.NS — Tata Consultancy Services
- INFY.NS — Infosys
- HDFCBANK.NS — HDFC Bank
- ITC.NS — ITC Limited

## 🛠️ Technology Stack

| Technology       | Purpose                               |
| ---------------- | ------------------------------------- |
| Python           | Core programming language             |
| Pandas           | Data manipulation and analysis        |
| NumPy            | Numerical computations                |
| yfinance         | Historical stock market data          |
| Scikit-learn     | Machine learning and model evaluation |
| SVM (RBF Kernel) | Stock direction classification        |
| Matplotlib       | Data visualization                    |
| Seaborn          | Model evaluation visualization        |
| Streamlit        | Interactive web dashboard             |

## ⚙️ Machine Learning Workflow

```text
Yahoo Finance
      |
      v
Historical OHLCV Data
      |
      v
Data Preprocessing
      |
      v
Technical Feature Engineering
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
SVM Classifier (RBF Kernel)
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

Historical stock market data is retrieved using Yahoo Finance.

The dataset contains:

- Open
- High
- Low
- Close
- Volume

### 2. Feature Engineering

The following technical features are generated:

| Feature       | Description                                   |
| ------------- | --------------------------------------------- |
| Daily Return  | Daily percentage price change                 |
| MA5           | Five-day moving average                       |
| MA10          | Ten-day moving average                        |
| Volatility    | Five-day rolling volatility                   |
| High-Low      | Difference between daily high and low         |
| Open-Close    | Difference between opening and closing prices |
| Volume Change | Change in trading volume                      |

### 3. Target Variable

The classification target represents the next trading day's direction:

- **UP (1):** Next closing price is higher than the current closing price.
- **DOWN (0):** Next closing price is lower than or equal to the current closing price.

### 4. Model Training

The project uses a Scikit-learn Pipeline consisting of:

1. StandardScaler for feature normalization.
2. Support Vector Classifier (SVC) with an RBF kernel.

### 5. Model Evaluation

The dataset is divided chronologically:

- Training dataset: 80%
- Testing dataset: 20%

The model is evaluated using:

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1-score

## 📊 Sample Model Performance

**Example: RELIANCE.NS**

| Evaluation Metric  | Result |
| ------------------ | -----: |
| Training Records   |    979 |
| Testing Records    |    245 |
| Test Accuracy      | 54.69% |
| Example Prediction |     UP |

*These values represent an example execution and may change with updated market data.*

**Note:** The current accuracy is modest. This project is an experimental machine learning prototype, not a validated trading system.

## 📁 Project Structure

```text
StockVision/
│
├── app.py                  # Streamlit dashboard
├── data.py                 # Yahoo Finance data collection
├── features.py             # Feature engineering
├── model.py                # SVM model implementation
├── main.py                 # End-to-end ML pipeline
├── test_data.py            # Data download testing
│
├── requirements.txt        # Python dependencies
├── .gitignore              # Git ignored files
└── README.md               # Project documentation
```

## 💻 Installation and Execution

### Prerequisites

- Python 3.9 or above
- Git
- Internet connection

### Step 1: Clone the Repository

```bash
git clone https://github.com/Shayar007/StockVision.git
cd StockVision
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the ML Pipeline

```bash
python main.py
```

### Step 5: Launch StockVision

```bash
streamlit run app.py
```

Open the local dashboard:

`http://localhost:8501`

## 🔮 Future Enhancements

- Compare SVM against Random Forest, XGBoost and other ML algorithms.
- Implement hyperparameter optimization.
- Improve model evaluation with time-series cross-validation.
- Add additional technical and macroeconomic indicators.
- Implement historical strategy backtesting with transaction costs.
- Deploy the dashboard to a cloud platform.

## ⚠️ Disclaimer

StockVision is an educational and experimental machine learning project.

Predictions are based on historical market data and should not be considered financial advice or investment recommendations. The model does not guarantee future market performance.

## 👨‍💻 Author

**Ayush Trivedi**

GitHub: [@Shayar007](https://github.com/Shayar007)

---

\<p align="center">   \<strong>StockVision — Turning Historical Market Data into Machine Learning Insights.\</strong> \</p>
