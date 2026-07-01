import streamlit as st
import pandas as pd
import sqlite3
import os
import matplotlib.pyplot as plt
import plotly.graph_objects as go

# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Advanced Stock Dashboard",
    page_icon="📈",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

h1,h2,h3,h4 {
    color:white;
}

[data-testid="stSidebar"] {
    background-color:#111827;
}

.stMetric {
    background-color:#111827;
    padding:15px;
    border-radius:15px;
    border:1px solid #00ffcc;
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# TITLE
# -----------------------------------

st.title("📈 AI Stock Market Dashboard")
st.markdown("### Interactive Analytics & Smart Insights")

# -----------------------------------
# DATABASE CONNECTION
# -----------------------------------

conn = sqlite3.connect(
    r"C:\Guvi\second project\stock_analysis.db"
)

# -----------------------------------
# LOAD CSV FILES
# -----------------------------------

folder = r"C:\Guvi\second project\top_50_csvs"

all_data = []

for file in os.listdir(folder):

    if file.endswith(".csv"):

        temp_df = pd.read_csv(
            os.path.join(folder, file)
        )

        temp_df.columns = (
            temp_df.columns.str.lower()
        )

        temp_df['ticker'] = (
            file.replace(".csv", "")
        )

        all_data.append(temp_df)

stock_df = pd.concat(all_data)

# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.title("📊 Dashboard Menu")

option = st.sidebar.radio(
    "Select Analysis",
    (
        "Dashboard",
        "Volatility",
        "Cumulative Return",
        "Gainers and Losers",
        "Correlation Matrix",
        "Sector Performance",
        "Individual Stock Analysis",
        "Compare Stocks"
    )
)

# -----------------------------------------------------------------------------------------------------------------------------------
#  1 DASHBOARD
# -----------------------------------------------------------------------------------------------------------------------------------

if option == "Dashboard":

    st.subheader("📌 Market Overview")

    col1,col2,col3,col4 = st.columns(4)

    with col1:

        st.metric(
            "📦 Total Stocks",
            stock_df['ticker'].nunique()
        )

    with col2:

        st.metric(
            "📈 Highest Price",
            round(stock_df['high'].max(),2)
        )

    with col3:

        st.metric(
            "📉 Lowest Price",
            round(stock_df['low'].min(),2)
        )

    with col4:

        st.metric(
            "📊 Total Records",
            len(stock_df)
        )

    st.markdown("---")

    # Leaderboard

    st.subheader("🏆 Top 10 Stocks")

    leaderboard = (
        stock_df.groupby('ticker')['close']
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    st.dataframe(leaderboard)

    # Closing Price Chart

    st.subheader("📈 Closing Price Distribution")

    st.line_chart(stock_df['close'])

    # Volume Chart

    if 'volume' in stock_df.columns:

        st.subheader("📦 Volume Distribution")

        st.bar_chart(
            stock_df['volume'].head(100)
        )

# -----------------------------------------------------------------------------------------------------------------------------------
# 2 VOLATILITY
# -----------------------------------------------------------------------------------------------------------------------------------

elif option == "Volatility":

    st.header("📉 Top Volatile Stocks")

    df = pd.read_sql(
        "SELECT * FROM volatility_table",
        conn
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    if "Ticker" in df.columns:

        st.bar_chart(
            df.set_index("Ticker")
        )

# -----------------------------------------------------------------------------------------------------------------------------
# 3 CUMULATIVE RETURN
# ------------------------------------------------------------------------------------------------------------------------------

elif option == "Cumulative Return":

    st.header("📈 Top Performing Stocks")

    df = pd.read_sql(
        "SELECT * FROM cumulative_return_table",
        conn
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    # Day Column

    stock_df['day'] = (
        stock_df.groupby('ticker')
        .cumcount()
    )

    # Daily Return

    stock_df['daily_return'] = (
        stock_df.groupby('ticker')['close']
        .pct_change()
    )

    # Cumulative Return

    stock_df['cumulative_return'] = (
        (1 + stock_df['daily_return'])
        .groupby(stock_df['ticker'])
        .cumprod() - 1
    )

    # Top 5

    if "Ticker" in df.columns:
        top5 = df['Ticker']

    else:
        top5 = df['ticker']

    fig, ax = plt.subplots(figsize=(12,6))

    for stock in top5:

        temp = stock_df[
            stock_df['ticker'] == stock
        ]

        ax.plot(
            temp['day'],
            temp['cumulative_return'],
            label=stock
        )

    ax.set_title(
        "Top 5 Performing Stocks"
    )

    ax.legend()

    ax.grid(True)

    st.pyplot(fig)

# ---------------------------------------------------------------------------------------------------------------------------------
# 4 GAINERS & LOSERS
# ---------------------------------------------------------------------------------------------------------------------------------

elif option == "Gainers and Losers":

    st.header("🚀 Gainers & 📉 Losers")

    # Load data
    df = pd.read_sql(
        "SELECT * FROM gainers_losers_table",
        conn
    )

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()

    # -----------------------------
    # CHECK REQUIRED COLUMNS
    # -----------------------------

    st.write("Columns:", df.columns)

    # -----------------------------
    # MONTH FILTER
    # -----------------------------

    if 'month' in df.columns:

        month_list = df['month'].dropna().unique()

        month_list = sorted(month_list)

        selected_month = st.selectbox(
            "📅 Select Month",
            ["All"] + list(month_list)
        )

        if selected_month != "All":

            df = df[
                df['month'] == selected_month
            ]

    # -----------------------------
    # FILTERS
    # -----------------------------

    col1, col2 = st.columns(2)

    with col1:

        stock_type = st.selectbox(
            "Select Type",
            ["All", "Gainer", "Loser"]
        )

    with col2:

        top_n = st.slider(
            "Top Stocks",
            5,
            20,
            5
        )

    # -----------------------------
    # TYPE FILTER
    # -----------------------------

    if stock_type != "All":

        if 'type' in df.columns:

            df = df[
                df['type'].str.lower() == stock_type.lower()
            ]

    # -----------------------------
    # TOP N
    # -----------------------------

    df = df.head(top_n)

    # -----------------------------
    # SHOW DATA
    # -----------------------------

    st.dataframe(
        df,
        use_container_width=True
    )

    # -----------------------------
    # DOWNLOAD BUTTON
    # -----------------------------

    csv = df.to_csv(index=False)

    st.download_button(
        "⬇ Download CSV",
        csv,
        "gainers_losers.csv",
        "text/csv"
    )

    # -----------------------------
    # TOP MOVER
    # -----------------------------

    if len(df) > 0:

        top_stock = df.iloc[0]

        if 'ticker' in df.columns:

            st.success(
                f"🚀 Top Mover: {top_stock['ticker']}"
            )

    # -----------------------------
    #  PERFORMANCE METER
    # -----------------------------

    if 'return' in df.columns:

        st.subheader("📊 Performance Meter")

        for i, row in df.iterrows():

            if 'ticker' in df.columns:

                st.write(row['ticker'])

            try:

                value = abs(float(row['return']))

                st.progress(
                    min(
                        int(value * 100),
                        100
                    )
                )

            except:

                st.warning("Invalid return value found")

    # -----------------------------
    # BAR CHART
    # -----------------------------

    if "ticker" in df.columns and "return" in df.columns:

        st.subheader("📈 Return Comparison")

        chart_df = df.set_index("ticker")

        st.bar_chart(
            chart_df["return"]
        )
# -------------------------------------------------------------------------------------------------------------------------------------
# 5 CORRELATION MATRIX
# -------------------------------------------------------------------------------------------------------------------------------------

elif option == "Correlation Matrix":

    st.header("🔗 Positive Stock Correlation Dashboard")

    # -----------------------------------
    # LOAD DATA
    # -----------------------------------

    df = pd.read_sql(
        "SELECT * FROM correlation_table",
        conn
    )

    # Rename columns
    df.columns = ["Stock1", "Stock2", "Correlation"]

    # -----------------------------------
    # KEEP ONLY POSITIVE CORRELATION
    # -----------------------------------

    df["Correlation"] = pd.to_numeric(
        df["Correlation"],
        errors="coerce"
    )

    df = df.dropna()

    # Only positive correlation
    df = df[df["Correlation"] > 0]

    # Sort highest correlation first
    df = df.sort_values(
        by="Correlation",
        ascending=False
    )

    # -----------------------------------
    # SHOW TABLE
    # -----------------------------------

    st.subheader("📋 Positive Correlation Table")

    st.dataframe(
        df,
        use_container_width=True
    )

    # -----------------------------------
    # STOCK LIST
    # -----------------------------------

    all_stocks = sorted(
        list(
            set(df["Stock1"]).union(set(df["Stock2"]))
        )
    )

    # -----------------------------------
    # SELECT STOCKS
    # -----------------------------------

    col1, col2 = st.columns(2)

    with col1:
        stock1 = st.selectbox(
            "📌 Select First Stock",
            all_stocks
        )

    with col2:
        stock2 = st.selectbox(
            "📌 Select Second Stock",
            all_stocks,
            index=1 if len(all_stocks) > 1 else 0
        )

    # -----------------------------------
    # FIND CORRELATION
    # -----------------------------------

    result = df[
        (
            (df["Stock1"] == stock1) &
            (df["Stock2"] == stock2)
        )
        |
        (
            (df["Stock1"] == stock2) &
            (df["Stock2"] == stock1)
        )
    ]

    # -----------------------------------
    # SHOW RESULT
    # -----------------------------------

    if not result.empty:

        corr_value = result.iloc[0]["Correlation"]

        st.subheader("📊 Positive Correlation Result")

        st.metric(
            label=f"{stock1} vs {stock2}",
            value=round(corr_value, 4)
        )

        # -----------------------------------
        # INTERPRETATION
        # -----------------------------------

        if corr_value >= 0.8:
            st.success("🔥 Strong Positive Correlation")

        elif corr_value >= 0.5:
            st.info("📈 Moderate Positive Correlation")

        else:
            st.warning("⚠️ Weak Positive Correlation")

        # -----------------------------------
        # BAR CHART
        # -----------------------------------

        chart_df = pd.DataFrame({
            "Comparison": [f"{stock1} vs {stock2}"],
            "Correlation": [corr_value]
        })

        st.subheader("📈 Correlation Visualization")

        st.bar_chart(
            chart_df.set_index("Comparison")
        )

    else:

        st.error(
            "No positive correlation found between selected stocks"
        )
# ----------------------------------------------------------------------------------------------------------------------------------
# 6 SECTOR PERFORMANCE
# ----------------------------------------------------------------------------------------------------------------------------------

elif option == "Sector Performance":

    st.header("🏭 Sector Performance")

    df = pd.read_sql(
        "SELECT * FROM sector_performance_table",
        conn
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    if 'sector' in df.columns:

        st.bar_chart(
            df.set_index("sector")
        )

# -------------------------------------------------------------------------------------------------------------------------------------
# 7 INDIVIDUAL STOCK ANALYSIS
# -------------------------------------------------------------------------------------------------------------------------------------

elif option == "Individual Stock Analysis":

    st.header("📌 Individual Stock Analysis")

    stock_list = sorted(
        stock_df['ticker'].unique()
    )

    # Search

    search_stock = st.text_input(
        "🔍 Search Stock"
    )

    filtered_stocks = [

        stock for stock in stock_list

        if search_stock.upper()
        in stock.upper()

    ]

    selected_stock = st.selectbox(
        "Select Stock",
        filtered_stocks
    )

    single_df = stock_df[
        stock_df['ticker'] == selected_stock
    ]

    # Tabs

    tab1,tab2,tab3 = st.tabs([
        "📈 Price",
        "📦 Volume",
        "📊 Statistics"
    ])

    # -----------------------------------
    # PRICE TAB
    # -----------------------------------

    with tab1:

        st.subheader(
            f"{selected_stock} Closing Price"
        )

        st.line_chart(
            single_df['close']
        )

        # Moving Average

        single_df['MA20'] = (
            single_df['close']
            .rolling(20)
            .mean()
        )

        single_df['MA50'] = (
            single_df['close']
            .rolling(50)
            .mean()
        )

        st.subheader("📉 Moving Average")

        st.line_chart(
            single_df[
                ['close','MA20','MA50']
            ]
        )

        # Prediction Line

        single_df['Prediction'] = (
            single_df['close']
            .rolling(5)
            .mean()
        )

        st.subheader("🤖 Prediction Trend")

        st.line_chart(
            single_df[
                ['close','Prediction']
            ]
        )

        # Buy Sell Signal

        latest_ma20 = (
            single_df['MA20'].iloc[-1]
        )

        latest_ma50 = (
            single_df['MA50'].iloc[-1]
        )

        if latest_ma20 > latest_ma50:

            signal = "🟢 BUY"

        elif latest_ma20 < latest_ma50:

            signal = "🔴 SELL"

        else:

            signal = "🟡 HOLD"

        st.metric(
            "Trading Signal",
            signal
        )

        # Candlestick

        if (
            'open' in single_df.columns and
            'high' in single_df.columns and
            'low' in single_df.columns and
            'close' in single_df.columns
        ):

            st.subheader(
                "🕯 Candlestick Chart"
            )

            fig = go.Figure(
                data=[
                    go.Candlestick(
                        open=single_df['open'],
                        high=single_df['high'],
                        low=single_df['low'],
                        close=single_df['close']
                    )
                ]
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # -----------------------------------
    # VOLUME TAB
    # -----------------------------------

    with tab2:

        if 'volume' in single_df.columns:

            st.subheader(
                "📦 Trading Volume"
            )

            st.bar_chart(
                single_df['volume']
            )

    # -----------------------------------
    # STATISTICS TAB
    # -----------------------------------

    with tab3:

        st.dataframe(
            single_df.describe(),
            use_container_width=True
        )

        # Daily Return

        single_df['daily_return'] = (
            single_df['close']
            .pct_change()
        )

        # Risk Meter

        volatility = (
            single_df['daily_return']
            .std()
        )

        if volatility > 0.05:

            risk = "High Risk 🔴"

        elif volatility > 0.02:

            risk = "Medium Risk 🟡"

        else:

            risk = "Low Risk 🟢"

        st.metric(
            "Risk Level",
            risk
        )

        # Histogram

        st.subheader(
            "📊 Return Distribution"
        )

        fig, ax = plt.subplots()

        ax.hist(
            single_df['daily_return']
            .dropna(),
            bins=30
        )

        st.pyplot(fig)

# ------------------------------------------------------------------------------------------------------------------------------------
# 8 COMPARE STOCKS
# ------------------------------------------------------------------------------------------------------------------------------------

elif option == "Compare Stocks":

    st.header("⚔ Compare Stocks")

    stock_list = sorted(
        stock_df['ticker'].unique()
    )

    stock1 = st.selectbox(
        "Select First Stock",
        stock_list
    )

    stock2 = st.selectbox(
        "Select Second Stock",
        stock_list,
        index=1
    )

    compare1 = stock_df[
        stock_df['ticker'] == stock1
    ]

    compare2 = stock_df[
        stock_df['ticker'] == stock2
    ]

    compare_df = pd.DataFrame({

        stock1:
        compare1['close']
        .reset_index(drop=True),

        stock2:
        compare2['close']
        .reset_index(drop=True)

    })

    st.line_chart(compare_df)

# -----------------------------------
# FOOTER
# -----------------------------------

st.markdown("---")

st.caption(
    "Built using Python, SQLite, Plotly & Streamlit"
)

# -----------------------------------
# CLOSE DATABASE
# -----------------------------------

conn.close()
