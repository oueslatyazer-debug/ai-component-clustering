import pandas as pd 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def main():
    df = pd.read_csv("data/components_cleaned.csv")

    vectorizer = TfidfVectorizer(max_features=500, stop_words="english")
    X = vectorizer.fit_transform(df["combined_text"])

    print("Data vectorizeed:", X.shape)
    

    n_clusters = 8

    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    df["cluster"] = kmeans.fit_predict(X)

    print("Clustering completed")

    for i in range(n_clusters):
        print(f"\nCluster {i}:")
        print(df[df["cluster"] == i]["component_name"].head(5).values)

    df.to_csv("data/components_clustered.csv", index=False)
    print("\nSaved clustered dataset!")

if __name__ == "__main__":
    main()


