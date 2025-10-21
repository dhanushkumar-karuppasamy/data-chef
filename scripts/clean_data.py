import pandas as pd
import numpy as np
import os

def clean_dataset(input_path, output_path):
    # Load dataset
    df = pd.read_csv(input_path)
    print(f"Loaded data: {df.shape[0]} rows, {df.shape[1]} columns")

    # Drop duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.fillna(df.mean(numeric_only=True))
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].fillna(df[col].mode()[0])

    # Optional: Strip spaces & standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Save cleaned data
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"✅ Cleaned dataset saved to {output_path}")
    return df


if __name__ == "__main__":
    input_file = "../data/raw_data.csv"
    output_file = "../outputs/cleaned_data.csv"
    clean_dataset(input_file, output_file)
