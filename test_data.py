from data import download_stock_data

stock_data = download_stock_data()

print("\nData successfully received!")
print(stock_data.tail())
