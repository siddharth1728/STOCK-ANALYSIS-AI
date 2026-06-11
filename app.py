import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error

st.set_page_config(
    page_title="AI Stock Price Prediction Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 AI Stock Price Prediction Dashboard")
st.caption("Built with Python, Streamlit, Scikit-Learn, Plotly and Yahoo Finance")

# --- SEARCH HISTORY (INITIALIZATION) ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- SIDEBAR CONFIGURATION ---
st.sidebar.header("Settings")

ticker = st.sidebar.selectbox(
    "Stock Symbol",
    ["AAPL", "MSFT", "TSLA", "NVDA", "GOOGL", "AMZN", "META", "NFLX", "AMD", "BTC-USD"],
    index=0
)

period = st.sidebar.selectbox(
    "Historical Data",
    ["6mo", "1y", "2y", "5y"],
    index=1
)

st.sidebar.divider()
watchlist = st.sidebar.multiselect(
    "⭐ Watchlist",
    ["AAPL", "MSFT", "TSLA", "NVDA", "GOOGL", "AMZN"],
    default=["AAPL", "MSFT"]
)

analyze = st.sidebar.button("Analyze Stock")

# --- SEARCH HISTORY DISPLAY ---
if analyze and ticker not in st.session_state.history:
    st.session_state.history.append(ticker)

if st.session_state.history:
    st.sidebar.divider()
    st.sidebar.subheader("🕒 Recent Searches")
    for stock in st.session_state.history:
        st.sidebar.markdown(f"`{stock}`")

# --- LIVE WATCHLIST QUICK FEED ---
st.subheader("⭐ Live Watchlist Quick Feed")
w_col = st.columns(len(watchlist) if len(watchlist) > 0 else 1)
for idx, stock in enumerate(watchlist):
    try:
        temp = yf.download(stock, period="5d", auto_adjust=True, progress=False)
        if not temp.empty:
            latest = temp["Close"].squeeze()
            w_col[idx % len(w_col)].metric(stock, f"${float(latest.iloc[-1]):.2f}")
    except Exception:
        w_col[idx % len(w_col)].text(f"{stock}: Unavailable")
st.divider()


# --- CORE PROCESSING PIPELINE ---
if analyze:
    try:
        ticker_obj = yf.Ticker(ticker)
        info = ticker_obj.info
        
        data = yf.download(
            ticker,
            period=period,
            auto_adjust=True,
            progress=False
        )

        if data.empty:
            st.error("Invalid Stock Symbol")
            st.stop()

        # Strip MultiIndex columns if yfinance returns them
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        # Squeeze to guarantee 1D data series
        close_col = data["Close"].squeeze()
        high_col = data["High"].squeeze()
        low_col = data["Low"].squeeze()
        open_col = data["Open"].squeeze()

        # --- Technical Indicators Calculations ---
        data["SMA20"] = close_col.rolling(20).mean()
        data["SMA50"] = close_col.rolling(50).mean()
        data["EMA20"] = close_col.ewm(span=20, adjust=False).mean()

        delta = close_col.diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        avg_gain = gain.rolling(14).mean()
        avg_loss = loss.rolling(14).mean()
        rs = avg_gain / avg_loss
        data["RSI"] = 100 - (100 / (1 + rs))

        # Safe float conversions
        current_price = float(close_col.iloc[-1])
        highest_price = float(high_col.max())
        lowest_price = float(low_col.min())

        # --- TABS ---
        tab1, tab2, tab3 = st.tabs([
            "📊 Dashboard",
            "🔮 Prediction Engine",
            "📉 Technical Analysis"
        ])

        # ==========================================
        # TAB 1: DASHBOARD
        # ==========================================
        with tab1:
            st.subheader(f"🏢 {info.get('longName', ticker)}")
            
            c_meta1, c_meta2, c_meta3 = st.columns(3)
            c_meta1.markdown(f"**Sector:** {info.get('sector', 'N/A')}")
            c_meta2.markdown(f"**Industry:** {info.get('industry', 'N/A')}")
            c_meta3.markdown(f"**Website:** [{info.get('website', 'N/A')}]({info.get('website', '#')})")
            
            st.write(info.get("longBusinessSummary", "No company summary available."))
            st.divider()
            
            st.subheader("📊 Key Market Statistics")
            stat1, stat2, stat3, stat4 = st.columns(4)
            
            market_cap = info.get('marketCap', 0)
            market_cap_str = f"${market_cap:,}" if market_cap else "N/A"
            div_yield = info.get('dividendYield')
            div_yield_str = f"{div_yield * 100:.2f}%" if div_yield else "N/A"

            stat1.metric("Current Price", f"${current_price:.2f}")
            stat2.metric("Market Cap", market_cap_str)
            stat3.metric("PE Ratio", info.get("trailingPE", "N/A"))
            stat4.metric("Dividend Yield", div_yield_str)
            
            st.divider()

            st.subheader("🕯️ Candlestick Chart")
            fig = go.Figure(
                data=[
                    go.Candlestick(
                        x=data.index, open=open_col, high=high_col, low=low_col, close=close_col
                    )
                ]
            )
            st.plotly_chart(fig, use_container_width=True)

            st.subheader("📋 Recent Stock Data (Last 10 Days)")
            st.dataframe(data.tail(10), use_container_width=True)

        # ==========================================
        # TAB 2: PREDICTION ENGINE
        # ==========================================
        with tab2:
            st.subheader("🤖 AI Predictive Modeling")
            
            ml_data = pd.DataFrame()
            ml_data["Close"] = close_col.values
            ml_data["Day"] = np.arange(len(ml_data))

            X = ml_data[["Day"]]
            y = ml_data["Close"]

            split = int(len(ml_data) * 0.8)
            X_train, X_test = X[:split], X[split:]
            y_train, y_test = y[:split], y[split:]

            # Linear Regression Model
            model = LinearRegression()
            model.fit(X_train, y_train)
            predictions = model.predict(X_test)
            rmse = np.sqrt(mean_squared_error(y_test, predictions))

            # Random Forest Model
            rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
            rf_model.fit(X_train, y_train)
            rf_predictions = rf_model.predict(X_test)
            rf_rmse = np.sqrt(mean_squared_error(y_test, rf_predictions))

            c1, c2 = st.columns(2)
            c1.metric("Linear Regression RMSE", f"{rmse:.2f}")
            c2.metric("Random Forest RMSE", f"{rf_rmse:.2f}")

            # Predict next day
            next_day = np.array([[len(ml_data)]])

            if rf_rmse < rmse:
                best_model = "Random Forest"
                future_price = float(rf_model.predict(next_day)[0])
            else:
                best_model = "Linear Regression"
                future_price = float(model.predict(next_day)[0])

            st.success(f"🏆 **Best Model:** {best_model}")

            confidence = max(0, min(100 - rf_rmse, 99))
            
            p_col1, p_col2, p_col3 = st.columns(3)
            p_col1.metric("Predicted Price (Next Day)", f"${future_price:.2f}")
            p_col2.metric("Confidence", f"{confidence:.1f}%")
            
            if future_price > current_price:
                p_col3.success("🟢 BUY SIGNAL")
            elif future_price < current_price:
                p_col3.error("🔴 SELL SIGNAL")
            else:
                p_col3.info("🟡 HOLD")

            st.divider()
            st.subheader("📈 Actual vs Predicted (Validation)")
            comparison = pd.DataFrame({
                "Actual": y_test.values,
                "Linear Regression": predictions.flatten(),
                "Random Forest": rf_predictions.flatten()
            })
            st.line_chart(comparison)

            st.divider()
            st.subheader("📅 7-Day Forward Forecast")
            future_days = np.arange(len(ml_data), len(ml_data) + 7).reshape(-1, 1)

            if best_model == "Random Forest":
                future_predictions = rf_model.predict(future_days).flatten()
            else:
                future_predictions = model.predict(future_days).flatten()

            forecast_df = pd.DataFrame({
                "Day": range(1, 8),
                "Predicted Price": future_predictions
            })

            st.line_chart(forecast_df.set_index("Day"))
            st.dataframe(forecast_df, use_container_width=True)

            forecast_csv = forecast_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="⬇️ Download Forecast Data",
                data=forecast_csv,
                file_name=f"{ticker}_forecast.csv",
                mime="text/csv"
            )

        # ==========================================
        # TAB 3: TECHNICAL ANALYSIS
        # ==========================================
        with tab3:
            st.subheader("📈 Technical Indicators")
            
            # Get latest values - simple and safe
            sma20 = float(data["SMA20"].iloc[-1]) if not pd.isna(data["SMA20"].iloc[-1]) else 0
            sma50 = float(data["SMA50"].iloc[-1]) if not pd.isna(data["SMA50"].iloc[-1]) else 0
            rsi = float(data["RSI"].iloc[-1]) if not pd.isna(data["RSI"].iloc[-1]) else 50
            
            t_col1, t_col2 = st.columns(2)
            
            with t_col1:
                st.markdown("**Moving Average Status**")
                if sma20 > 0 and sma50 > 0:
                    if sma20 > sma50:
                        st.success("📈 Bullish Trend (SMA20 > SMA50)")
                    else:
                        st.error("📉 Bearish Trend (SMA20 ≤ SMA50)")
                else:
                    st.info("⏳ Insufficient data (need 50+ days)")

            with t_col2:
                st.markdown(f"**RSI Level:** `{rsi:.1f}`")
                if rsi > 70:
                    st.error("⚠️ Overbought Zone")
                elif rsi < 30:
                    st.success("💎 Oversold Zone")
                else:
                    st.info("📊 Neutral Zone")

            st.divider()
            
            st.subheader("Moving Averages Chart")
            indicator_df = pd.DataFrame({
                "Close": close_col,
                "SMA20": data["SMA20"],
                "SMA50": data["SMA50"],
                "EMA20": data["EMA20"]
            })
            st.line_chart(indicator_df)
            
            st.divider()
            st.subheader("Volatility Analysis")
            
            returns = close_col.pct_change()
            volatility = float(returns.std() * 100)
            
            v_col1, v_col2 = st.columns(2)
            v_col1.metric("Historical Volatility", f"{volatility:.2f}%")
            
            with v_col2:
                st.markdown("**Market Insight**")
                if rsi < 30:
                    st.info("Stock looks oversold - potential bounce expected")
                elif rsi > 70:
                    st.info("Stock looks overbought - pullback possible")
                else:
                    st.info("Stock trading in neutral zone - consolidating")

    except Exception as e:
        st.error(f"Error: {str(e)}")