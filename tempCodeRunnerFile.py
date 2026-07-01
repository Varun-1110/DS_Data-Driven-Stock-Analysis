
import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Folder path
folder_path = r"C:\Guvi\second project\top_50_csvs"

# Output CSV
output_csv = r"C:\Guvi\second project\correlation_matrix.csv"

stock_data = {}

# Read files
for file in os.listdir(folder_path):

    if file.endswith(".csv"):

        file_path = os.path.join(folder_path, file)

        df = pd.read_csv(file_path)

        # Lowercase columns
        df.columns = df.columns.str.lower()

        # Check close column
        if 'close' in df.columns:

            # Convert close to numeric
            df['close'] = pd.to_numeric(
                df['close'],
                errors='coerce'
            )

            # Calculate daily return
            daily_return = df['close'].pct_change()

            # Store returns
            stock_name = file.replace(".csv", "")

            stock_data[stock_name] = daily_return

# Create dataframe
combined_df = pd.DataFrame(stock_data)

# Remove NaN values
combined_df = combined_df.dropna()

# Correlation matrix
correlation_matrix = combined_df.corr()

# Save CSV
correlation_matrix.to_csv(output_csv)

print("\nCorrelation Matrix:\n")
print(correlation_matrix)

# Heatmap
plt.figure(figsize=(20,15))

sns.heatmap(
    correlation_matrix,
    cmap="coolwarm",
    annot=True,
    fmt=".2f"
)

plt.title("Stock Return Correlation Heatmap")

plt.xticks(rotation=90)

plt.yticks(rotation=0)

plt.tight_layout()

plt.show()

