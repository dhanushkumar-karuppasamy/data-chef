import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

def visualize_dataset(input_path, output_dir):
    # Load cleaned dataset
    df = pd.read_csv(input_path)
    os.makedirs(output_dir, exist_ok=True)

    # Numeric columns
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns

    # 1️⃣ Histograms for numeric columns
    for col in numeric_cols:
        plt.figure(figsize=(6,4))
        sns.histplot(df[col], kde=True)
        plt.title(f"Distribution of {col}")
        plt.tight_layout()
        plt.savefig(f"{output_dir}/{col}_distribution.png")
        plt.close()

    # 2️⃣ Correlation heatmap
    plt.figure(figsize=(10,6))
    sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/correlation_heatmap.png")
    plt.close()

    print(f"✅ All plots saved in {output_dir}")


if __name__ == "__main__":
    visualize_dataset("../outputs/cleaned_data.csv", "../outputs/plots")
