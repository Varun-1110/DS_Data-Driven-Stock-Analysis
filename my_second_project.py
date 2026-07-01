import os
import pandas as pd
import yaml

# Define your folder path
folder_path = r"C:\Guvi\second project\all data"

# Collect all .yaml file paths
yaml_files = [os.path.join(folder_path, f)
              for f in os.listdir(folder_path)
              if f.endswith(".yaml")]

# Initialize an empty list to store DataFrames
df_list = []

# Loop through each file, load YAML, convert to DataFrame
for file in yaml_files:
    with open(file, "r") as stream:
        data = yaml.safe_load(stream)
        # Convert YAML dict/list into DataFrame
        df = pd.DataFrame(data)
        df_list.append(df)

# Concatenate all DataFrames into one
final_df = pd.concat(df_list, ignore_index=True)

print(final_df.head())
# *************************************************************************
# creating top 50 csv files

# Create folder
folder_name = "top_50_csvs"
os.makedirs(folder_name, exist_ok=True)

# Get unique tickers
tickers = final_df['Ticker'].unique()

# Loop through tickers
for ticker in tickers:

    # Filter data
    ticker_data = final_df[final_df['Ticker'] == ticker]

    # Save inside folder
    ticker_data.to_csv(f"{folder_name}/{ticker}.csv", index=False)

    print(f"{ticker} file saved")

# *****************************************************************************#



