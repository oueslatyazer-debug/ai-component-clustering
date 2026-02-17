import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def find_similar(query, df, vectorizer, X, top_k=5):
    q_vec = vectorizer.transform([query])
    sims = cosine_similarity(q_vec, X).flatten()
    top_idx = sims.argsort()[::-1][:top_k]
    return df.iloc[top_idx][["part_number", "component_name", "description", "category"]], sims[top_idx]

def main():
    df = pd.read_csv("data/components_cleaned.csv")

    vectorizer = TfidfVectorizer(max_features=500, stop_words="english")
    X = vectorizer.fit_transform(df["combined_text"])

    print("Ready. Type a query (or press Enter to stop).")

    while True:
        query = input("\nSearch query: ").strip().lower()
        if query == "":
            print("Bye!")
            break

        results, scores = find_similar(query, df, vectorizer, X, top_k=5)

        print("\nTop matches:")
        for i, (idx, row) in enumerate(results.iterrows()):
            print(f"{i+1}. [{scores[i]:.3f}] {row['component_name']} | {row['category']} | {row['part_number']}")
            print(f"   {row['description']}")

if __name__ == "__main__":
    main()