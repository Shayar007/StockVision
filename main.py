from data import download_stock_data
from features import create_features
from model import train_model, evaluate_model

# Step 1: Download stock data
data = download_stock_data()

# Step 2: Create machine learning features
X, y = create_features(data)

# Step 3: Remove the latest row from training
# because its next-day direction is not yet known
valid = y.notna()
X_labeled = X.loc[valid]
y_labeled = y.loc[valid].astype(int)

# Step 4: Chronological 80-20 split
split = int(len(X_labeled) * 0.80)

X_train = X_labeled.iloc[:split]
X_test = X_labeled.iloc[split:]

y_train = y_labeled.iloc[:split]
y_test = y_labeled.iloc[split:]

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Step 5: Train and evaluate model
model = train_model(X_train, y_train)
evaluate_model(model, X_test, y_test)

# Step 6: Train final model on all labeled records
final_model = train_model(X_labeled, y_labeled)

# Step 7: Predict direction for the next trading day
latest_data = X.iloc[[-1]]
prediction = final_model.predict(latest_data)[0]

print("\n-----------------------------")
print("NEXT TRADING DAY PREDICTION")
print("-----------------------------")

if prediction == 1:
    print("Predicted Direction: UP")
else:
    print("Predicted Direction: DOWN")

print("\nProject completed successfully!")
import joblib

joblib.dump(final_model, "stock_direction_svm.pkl")

print("\nTrained model saved successfully!")
