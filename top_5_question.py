# ****************************************************************************************************************************************
# 1 Volatility Analysis:
import os
import pandas as pd
import matplotlib.pyplot as plt

# Folder path
folder = r"C:\Guvi\second project\top_50_csvs"

data = []

# Read all csv files
for file in os.listdir(folder):

    if file.endswith(".csv"):

        df = pd.read_csv(os.path.join(folder, file))

        # lowercase column names
        df.columns = df.columns.str.lower()

        # add ticker name
        df['ticker'] = file.replace(".csv", "")

        data.append(df)

# Combine all files
df = pd.concat(data)

# Convert date
df['date'] = pd.to_datetime(df['date'])

# Daily return
df['daily_return'] = df.groupby('ticker')['close'].pct_change()

# Volatility
volatility = df.groupby('ticker')['daily_return'].std().reset_index()

# Rename columns
volatility.columns = ['Ticker', 'Volatility']

# Top 10 volatile stocks
top10 = volatility.sort_values(
    by='Volatility',
    ascending=False
).head(10)

# Save csv
top10.to_csv("top10_volatile_stocks.csv", index=False)

# Print dataframe
print(top10)

# Bar chart
plt.figure(figsize=(10,5))

plt.bar(top10['Ticker'], top10['Volatility'])

plt.xlabel("Ticker")
plt.ylabel("Volatility")
plt.title("Top 10 Most Volatile Stocks")

plt.show()

# **********************************************************************************************************************************
# 2 Cumulative Return Over Time:
'''import os
import pandas as pd
import matplotlib.pyplot as plt

# Folder path
folder = r"C:\Guvi\second project\top_50_csvs"

data = []

# Read all CSV files
for file in os.listdir(folder):

    if file.endswith(".csv"):

        df = pd.read_csv(os.path.join(folder, file))

        # lowercase columns
        df.columns = df.columns.str.lower()

        # add ticker name
        df['ticker'] = file.replace(".csv", "")

        data.append(df)

# Combine all files
df = pd.concat(data)

# Create index column
df['day'] = df.groupby('ticker').cumcount()

# Daily return
df['daily_return'] = df.groupby('ticker')['close'].pct_change()

# Cumulative return
df['cumulative_return'] = (
    (1 + df['daily_return'])
    .groupby(df['ticker'])
    .cumprod() - 1
)

# Final cumulative return
final_return = (
    df.groupby('ticker')['cumulative_return']
    .last()
    .reset_index()
)

# Top 5 stocks
top5 = final_return.sort_values(
    by='cumulative_return',
    ascending=False
).head(5)

# Save CSV
top5.to_csv("top5_cumulative_return.csv", index=False)

# Print output
print(top5)

# Plot
plt.figure(figsize=(12,6))

for stock in top5['ticker']:

    stock_data = df[df['ticker'] == stock]

    plt.plot(
        stock_data['day'],
        stock_data['cumulative_return'],
        label=stock
    )

plt.xlabel("Days")
plt.ylabel("Cumulative Return")
plt.title("Top 5 Performing Stocks")
plt.legend()
plt.grid(True)

plt.show()'''



# **************************************************************************************************************************************
#  3 Sector-wise Performance:

# empty data frame
'''import os
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Folder path containing stock CSVs
# -----------------------------------
folder = r"C:\Guvi\second project\top_50_csvs"

# -----------------------------------
# Read Sector CSV File
# -----------------------------------
sector_df = pd.read_csv(
    r"C:\Guvi\second project\Sector_data - Sheet1.csv"
)

# Convert column names to lowercase
sector_df.columns = sector_df.columns.str.lower()

# Rename first column as ticker
sector_df.rename(
    columns={sector_df.columns[0]: 'ticker'},
    inplace=True
)

# Convert ticker names to uppercase
sector_df['ticker'] = (
    sector_df['ticker']
    .astype(str)
    .str.upper()
)

# -----------------------------------
# Read All Stock CSV Files
# -----------------------------------
all_data = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        file_path = os.path.join(folder, file)

        # Read CSV
        df = pd.read_csv(file_path)

        # Convert columns to lowercase
        df.columns = df.columns.str.lower()

        # Convert close column to numeric
        df['close'] = pd.to_numeric(
            df['close'],
            errors='coerce'
        )

        # Remove missing close values
        df = df.dropna(subset=['close'])

        # Add ticker column
        df['ticker'] = (
            file.replace(".csv", "")
            .upper()
        )

        all_data.append(df)

# -----------------------------------
# Combine All Stock Data
# -----------------------------------
stock_df = pd.concat(
    all_data,
    ignore_index=True
)

# Convert date column
stock_df['date'] = pd.to_datetime(
    stock_df['date']
)

# Sort data
stock_df = stock_df.sort_values(
    by=['ticker', 'date']
)

# -----------------------------------
# Calculate Yearly Return
# -----------------------------------
yearly_return = (
    stock_df.groupby('ticker')['close']
    .apply(
        lambda x:
        ((x.iloc[-1] - x.iloc[0])
        / x.iloc[0]) * 100
    )
    .reset_index()
)

# Rename columns
yearly_return.columns = [
    'ticker',
    'yearly_return'
]

# -----------------------------------
# Merge with Sector Data
# -----------------------------------
merged_df = pd.merge(
    yearly_return,
    sector_df,
    on='ticker'
)

# -----------------------------------
# Calculate Average Yearly Return
# for Each Sector
# -----------------------------------
sector_performance = (
    merged_df.groupby('sector')['yearly_return']
    .mean()
    .reset_index()
)

# -----------------------------------
# Save Output CSV
# -----------------------------------
sector_performance.to_csv(
    r"C:\Guvi\second project\sector_performance.csv",
    index=False
)

# -----------------------------------
# Display DataFrame
# -----------------------------------
print("\nAverage Yearly Return by Sector:\n")
print(sector_performance)

# -----------------------------------
# Visualization
# -----------------------------------
plt.figure(figsize=(12,6))

plt.bar(
    sector_performance['sector'],
    sector_performance['yearly_return']
)

plt.xlabel("Sector")
plt.ylabel("Average Yearly Return (%)")
plt.title("Average Yearly Return by Sector")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()'''


#  ************************************************************************************************************************************
#  4. Stock Price Correlation:
'''import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------------
# Folder path
# -----------------------------------

folder_path = r"C:\Guvi\second project\top_50_csvs"

# Store stock prices
stock_data = {}

# -----------------------------------
# Read CSV files
# -----------------------------------

for file in os.listdir(folder_path):

    if file.endswith(".csv"):

        file_path = os.path.join(
            folder_path,
            file
        )

        # Read CSV
        df = pd.read_csv(file_path)

        # Lowercase columns
        df.columns = df.columns.str.lower()

        # Check close column
        if 'close' in df.columns:

            # Convert close prices
            df['close'] = pd.to_numeric(
                df['close'],
                errors='coerce'
            )

            # Remove missing values
            df = df.dropna(subset=['close'])

            # Stock name
            stock_name = (
                file.replace(".csv", "")
            )

            # Store closing prices
            stock_data[stock_name] = (
                df['close']
            )

# -----------------------------------
# Create Combined DataFrame
# -----------------------------------

combined_df = pd.DataFrame(
    stock_data
)

combined_df = combined_df.dropna()

# -----------------------------------
# Correlation Matrix
# -----------------------------------

correlation_matrix = (
    combined_df.corr()
)

# -----------------------------------
# Get Top 10 Highly Correlated Stocks
# -----------------------------------

correlation_pairs = (
    correlation_matrix.unstack()
)

# Remove self-correlation
correlation_pairs = (
    correlation_pairs[
        correlation_pairs.index.get_level_values(0)
        !=
        correlation_pairs.index.get_level_values(1)
    ]
)

# Sort highest correlations
top_pairs = (
    correlation_pairs
    .sort_values(ascending=False)
)

# Remove duplicate pairs
top_pairs = (
    top_pairs[
        ~top_pairs.index.duplicated()
    ]
)

# Get top 10
top10_pairs = top_pairs.head(10)

# -----------------------------------
# Extract Unique Stocks
# -----------------------------------

top_stocks = list(set(

    [pair[0] for pair in top10_pairs.index]

    +

    [pair[1] for pair in top10_pairs.index]

))

# -----------------------------------
# Create Top 10 Correlation Matrix
# -----------------------------------

top_corr_matrix = (
    correlation_matrix.loc[
        top_stocks,
        top_stocks
    ]
)

# -----------------------------------
# Save CSV
# -----------------------------------

top_corr_matrix.to_csv(
    r"C:\Guvi\second project\top10_correlation_heatmap.csv"
)

# -----------------------------------
# Print Output
# -----------------------------------

print("\nTop 10 Correlated Stocks Heatmap Data:\n")

print(top_corr_matrix)

# -----------------------------------
# Heatmap Visualization
# -----------------------------------

plt.figure(figsize=(12,10))

sns.heatmap(

    top_corr_matrix,

    annot=True,

    cmap="coolwarm",

    fmt=".2f",

    linewidths=0.5
)

plt.title(
    "Top 10 Highly Correlated Stocks Heatmap"
)

plt.xticks(rotation=90)

plt.yticks(rotation=0)

plt.tight_layout()

plt.show()'''


# ************************************************************************************************************************************
 # 5. Top 5 Gainers and Losers (Month-wise):

'''import os
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------------
# Top 5 Gainers and Losers (Month-wise)
# -----------------------------------

# Folder path
folder_path = r"C:\Guvi\second project\top_50_csvs"

# Output CSV
output_csv = r"C:\Guvi\second project\top5_gainers_losers.csv"

# Store monthly return data
monthly_returns = []

# -----------------------------------
# Read All Stock CSV Files
# -----------------------------------

for file in os.listdir(folder_path):

    if file.endswith(".csv"):

        file_path = os.path.join(
            folder_path,
            file
        )

        try:

            # Read CSV
            df = pd.read_csv(file_path)

            # Lowercase columns
            df.columns = df.columns.str.lower()

            # Check required columns
            if 'date' in df.columns and 'close' in df.columns:

                # Convert date column
                df['date'] = pd.to_datetime(
                    df['date'],
                    errors='coerce'
                )

                # Convert close column
                df['close'] = pd.to_numeric(
                    df['close'],
                    errors='coerce'
                )

                # Remove missing values
                df = df.dropna(
                    subset=['date', 'close']
                )

                # Sort by date
                df = df.sort_values(
                    by='date'
                )

                # Create month column
                df['month'] = (
                    df['date']
                    .dt.strftime('%Y-%m')
                )

                # -----------------------------------
                # Monthly First and Last Price
                # -----------------------------------

                monthly_data = (
                    df.groupby('month')['close']
                    .agg(['first', 'last'])
                    .reset_index()
                )

                # -----------------------------------
                # Monthly Return Percentage
                # -----------------------------------

                monthly_data['return_percentage'] = (
                    (
                        monthly_data['last']
                        - monthly_data['first']
                    )
                    / monthly_data['first']
                ) * 100

                # Add stock name
                monthly_data['stock'] = (
                    file.replace(".csv", "")
                )

                # Keep required columns
                monthly_data = monthly_data[
                    [
                        'month',
                        'stock',
                        'return_percentage'
                    ]
                ]

                # Append data
                monthly_returns.append(
                    monthly_data
                )

        except Exception as e:

            print(f"Error in {file}: {e}")

# -----------------------------------
# Combine All Stock Monthly Returns
# -----------------------------------

all_returns = pd.concat(
    monthly_returns,
    ignore_index=True
)

# -----------------------------------
# Get Top 5 Gainers and Losers
# for Each Month
# -----------------------------------

final_data = []

months = sorted(
    all_returns['month'].unique()
)

for month in months:

    # Filter month data
    month_data = all_returns[
        all_returns['month'] == month
    ]

    # Top 5 Gainers
    top_gainers = month_data.nlargest(
        5,
        'return_percentage'
    )

    top_gainers['type'] = 'Gainer'

    # Top 5 Losers
    top_losers = month_data.nsmallest(
        5,
        'return_percentage'
    )

    top_losers['type'] = 'Loser'

    # Combine
    combined = pd.concat(
        [top_gainers, top_losers]
    )

    final_data.append(combined)

# -----------------------------------
# Final DataFrame
# -----------------------------------

final_df = pd.concat(
    final_data,
    ignore_index=True
)

# -----------------------------------
# Save CSV
# -----------------------------------

final_df.to_csv(
    output_csv,
    index=False
)

print("\nTop 5 Gainers and Losers:")
print(final_df)

# -----------------------------------
# Visualization
# 12 Monthly Charts
# -----------------------------------

fig, axes = plt.subplots(
    6,
    2,
    figsize=(18,30)
)

axes = axes.flatten()

# Plot each month
for i, month in enumerate(months[:12]):

    month_df = final_df[
        final_df['month'] == month
    ]

    axes[i].bar(
        month_df['stock'],
        month_df['return_percentage']
    )

    axes[i].set_title(
        f"{month} - Top 5 Gainers & Losers"
    )

    axes[i].set_ylabel(
        "Return (%)"
    )

    axes[i].tick_params(
        axis='x',
        rotation=90
    )

# Layout
plt.tight_layout()

# Main title
fig.suptitle(
    "Top 5 Gainers and Losers by Month",
    fontsize=24,
    y=1.02
)

# Show charts
plt.show()'''
