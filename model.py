from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

def train_model(X_train, y_train):
    model = Pipeline([
        ("scaler", StandardScaler()),
        ("svm", SVC(kernel="rbf", C=1, gamma="scale"))
    ])

    model.fit(X_train, y_train)
    return model

def evaluate_model(model, X_test, y_test):
    predictions = model.predict(X_test)

    print("\nMODEL ACCURACY:", round(accuracy_score(y_test, predictions) * 100, 2), "%")
    print("\nCLASSIFICATION REPORT:")
    print(classification_report(y_test, predictions, zero_division=0))

    print("\nCONFUSION MATRIX:")
    print(confusion_matrix(y_test, predictions))
