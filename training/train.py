import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from pathlib import Path
from explore import load_data

MODEL_PATH = Path(__file__).resolve().parent / "../saved_models/trained_model.joblib"

def main():
    df = load_data()
    X = df["text"]
    y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=3
    )
    print("Train size:", X_train.shape, "Test size:", X_test.shape)

    fe = TfidfVectorizer(min_df=1, stop_words="english", lowercase=True)
    X_train_fe = fe.fit_transform(X_train)
    X_test_fe = fe.transform(X_test)

    model = LogisticRegression()
    model.fit(X_train_fe, y_train)

    train_pred = model.predict(X_train_fe)
    test_pred = model.predict(X_test_fe)
    print("Training accuracy:", accuracy_score(y_train, train_pred))
    print("Test accuracy:", accuracy_score(y_test, test_pred))

    print(classification_report(y_test, test_pred, target_names=["Spam", "Ham"], digits=4))
    print(pd.DataFrame(
        confusion_matrix(y_test, test_pred),
        index=["Actual Spam", "Actual Ham"],
        columns=["Predicted Spam", "Predicted Ham"],
    ))

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump((fe, model), MODEL_PATH)
    print("Model saved to", MODEL_PATH)

    input_mail = ["seems that revision wasn't merged into all branches, "
                  "please go ahead and merge that in with the current work"]
    prediction = model.predict(fe.transform(input_mail))
    print("Ham mail" if prediction[0] == 1 else "Spam mail")

if __name__ == "__main__":
    main()