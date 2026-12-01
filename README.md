\# StockVision — AI-Powered Stock Market Direction Prediction



StockVision is a machine learning project that uses a Support Vector Machine (SVM) with an RBF kernel to predict the next trading day's stock price direction (UP or DOWN).



It retrieves historical market data from Yahoo Finance, calculates technical indicators, evaluates the model using chronological train-test splitting, and displays results through an interactive Streamlit dashboard.



\## Features



\- Historical stock market data using Yahoo Finance

\- Interactive stock selection:

&#x20; - RELIANCE.NS

&#x20; - TCS.NS

&#x20; - INFY.NS

&#x20; - HDFCBANK.NS

&#x20; - ITC.NS

\- Technical indicators:

&#x20; - Daily returns

&#x20; - 5-day moving average

&#x20; - 10-day moving average

&#x20; - Rolling volatility

&#x20; - High-low price range

&#x20; - Open-close price difference

&#x20; - Volume change

\- SVM classifier with RBF kernel

\- Chronological 80:20 train-test split

\- Model evaluation using accuracy, confusion matrix and classification report

\- Next-trading-day direction prediction

\- Interactive Streamlit dashboard

\- Historical price visualization and CSV data download



\## Technology Stack



\- Python

\- Pandas and NumPy

\- yfinance

\- Scikit-learn

\- Matplotlib and Seaborn

\- Streamlit



\## Project Structure



```text

StockPricePrediction/

│

├── app.py                  # Interactive Streamlit dashboard

├── data.py                 # Yahoo Finance data retrieval

├── features.py             # Feature engineering and target creation

├── model.py                # SVM model training and evaluation

├── main.py                 # End-to-end ML pipeline

├── test\_data.py            # Data download testing

├── requirements.txt        # Python dependencies

├── .gitignore              # Files excluded from Git

└── README.md               # Project documentation

```



\## Installation and Setup



\### 1. Clone the repository



```bash

git clone https://github.com/YOUR-USERNAME/StockVision.git

cd StockVision

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



Activate it on Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Run the machine learning pipeline



```bash

python main.py

```



\### 5. Launch the dashboard



```bash

streamlit run app.py

```



Open the local URL displayed in your terminal, usually `http://localhost:8501`.



\## Machine Learning Methodology



1\. Historical OHLCV data is downloaded from Yahoo Finance.

2\. Technical indicators are calculated from historical market data.

3\. The target variable represents whether the next trading day's closing price is higher or lower than the current day's closing price.

4\. The dataset is divided chronologically into 80% training and 20% testing data.

5\. A Scikit-learn Pipeline applies feature scaling followed by an SVM classifier using an RBF kernel.

6\. The model is evaluated on the held-out test data.

7\. A final model is trained on the available labeled historical data to generate the next-day direction estimate.



\## Sample Model Results



Example run for RELIANCE.NS:



| Metric | Result |

|---|---:|

| Training records | 979 |

| Testing records | 245 |

| Test accuracy | 54.69% |

| Example predicted direction | UP |



Results may change as Yahoo Finance data changes or the model is retrained.



\## Limitations



\- Stock markets are affected by many factors that are not represented in this model.

\- The model uses historical price and volume-derived features.

\- A modest test accuracy does not establish a reliable trading strategy.

\- The prediction is experimental and is not financial advice.

\- Historical performance does not guarantee future results.



\## Future Improvements



\- Compare SVM with Random Forest, XGBoost and other classifiers.

\- Add hyperparameter tuning and cross-validation.

\- Evaluate precision, recall, F1-score and directional performance over multiple periods.

\- Add transaction costs and a realistic backtesting framework.

\- Introduce additional market and macroeconomic features.

\- Deploy the dashboard to a cloud hosting platform.



\## Author



Developed as a Python and Machine Learning portfolio project.



\*\*StockVision — Explore market direction with machine learning.\*\*

