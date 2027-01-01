from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "../data/spam_Emails_data.csv"

def load_data():
    """Load the dataset, fill missing values and encode the labels."""
    df = pd.read_csv(DATA_PATH)
    df = df.fillna("")
    df["label"] = df["label"].map({"Spam": 0, "Ham": 1})
    return df

def main():
    raw_df = pd.read_csv(DATA_PATH)
    print("First rows:\n", raw_df.head())
    print("\nNull values:\n", raw_df.isnull().sum())

    df = load_data()
    print("\nNull values after filling:\n", df.isnull().sum())
    print("\nShape:", df.shape)
    print("\nLabel counts (Spam = 0, Ham = 1):\n", df["label"].value_counts())

if __name__ == "__main__":
    main()
