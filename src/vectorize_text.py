import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer


def main():
    df = pd.read_csv("data/components_cleaned.csv")

    print("loaded cleaned dataset:", df.shape)


    vectorizer = TfidfVectorizer(
        max_features = 500,
        stop_words = "english"
    )

    X = vectorizer.fit_transform(df["combined_text"])
    print("Vectorized shape:", X.shape)

    feature_names = vectorizer.get_feature_names_out()

    print("Example feature:", feature_names[:20])

if __name__ == "__main__":
    main()


