import pandas as pd
import re

def clean_text(text):
    if pd.isna(text):
        return ""
    
    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]", " ", text)       # If ^ is inside square brackets at the beginning -> it means NOT
                                                   # If ^ is outside -> it means start of string
    text = re.sub(r"\s+", " ", text).strip()
    
    return text


def main():
    df = pd.read_csv("data/components.csv")
    print ("Original shape:", df.shape)
    
    df = df.fillna("")

    text_columns = ["component_name", "description", "material", "process", "standard"]

    for col in text_columns:
        df[col] = df[col].apply(clean_text)
    
    df["combined_text"] = (
        df["component_name"] + " " +
        df["description"] + " " +
        df["material"] + " " +
        df["process"] + " " +
        df["standard"]
    )

    print("Cleaned shape:", df.shape)

    df.to_csv("data/components_cleaned.csv", index=False)

    print("Saved cleaned dataset!")

    
if __name__ == "__main__":
        main()
       













    



