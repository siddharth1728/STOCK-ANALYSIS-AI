# 📈 AI Stock Price Prediction Dashboard

A powerful, interactive Streamlit application that analyzes stock prices using machine learning, technical indicators, and real-time financial data from Yahoo Finance.

## 🌟 Features

### 📊 Dashboard Tab
- **Real-time Stock Information**
  - Company name, sector, and industry details
  - Business summary and website link
  - Current price, market cap, P/E ratio, dividend yield
  
- **Candlestick Chart**
  - Interactive candlestick visualization using Plotly
  - Shows open, high, low, and close prices
  - Full zoom and pan capabilities

- **Historical Data Table**
  - Last 10 days of stock data
  - Shows all OHLC (Open, High, Low, Close) values

### 🔮 Prediction Engine Tab
- **Dual ML Models**
  - Linear Regression model
  - Random Forest Regressor (100 estimators)
  
- **Automatic Best Model Selection**
  - Compares RMSE scores
  - Selects model with lower error rate
  
- **Next Day Price Prediction**
  - Predicts stock price for the next trading day
  - Confidence percentage based on model performance
  - BUY/SELL/HOLD signals based on prediction
  
- **7-Day Forecast**
  - Forward-looking price predictions
  - Downloadable CSV with forecast data
  
- **Model Performance Visualization**
  - Actual vs predicted prices comparison
  - Training/validation split analysis

### 📉 Technical Analysis Tab
- **Moving Averages**
  - SMA 20 (Simple Moving Average - 20 days)
  - SMA 50 (Simple Moving Average - 50 days)
  - EMA 20 (Exponential Moving Average - 20 days)
  - Trend detection (Bullish/Bearish)

- **Relative Strength Index (RSI)**
  - 14-period RSI calculation
  - Overbought (>70), Oversold (<30), Neutral zones
  - Market insight messages

- **Volatility Analysis**
  - Historical volatility percentage
  - Price action insights
  - Risk assessment

- **Price Action Chart**
  - Interactive multi-line chart
  - Shows price with all moving averages
  - Easy trend visualization

## 📋 System Requirements

### Python Version
- Python 3.7 or higher

### Required Libraries
```
streamlit>=1.28.0
yfinance>=0.2.32
pandas>=1.3.0
numpy>=1.21.0
scikit-learn>=1.0.0
plotly>=5.0.0
```

## 🚀 Installation

### Step 1: Clone or Download
```bash
git clone <repository-url>
cd stock-dashboard
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install streamlit yfinance pandas numpy scikit-learn plotly
```

## 📖 How to Use

### Starting the Application
```bash
streamlit run stock_dashboard_simplified.py
```

The application will open in your default browser at `http://localhost:8501`

### Using the Sidebar

1. **Stock Symbol Selection**
   - Choose from popular stocks (AAPL, MSFT, TSLA, NVDA, GOOGL, AMZN, META, NFLX, AMD, BTC-USD)
   - Or type a custom symbol

2. **Historical Data Period**
   - Select data range: 6 months, 1 year, 2 years, or 5 years
   - More data = more accurate predictions

3. **Watchlist**
   - Select stocks to monitor
   - View live prices in the Quick Feed section

4. **Analyze Stock Button**
   - Click to fetch data and run analysis
   - First run may take 10-20 seconds

### Dashboard Tab
- View company information and key metrics
- Analyze candlestick patterns
- Review historical data

### Prediction Engine Tab
- Check next day's predicted price
- Compare Linear Regression vs Random Forest models
- View 7-day forecast
- Download forecast data as CSV
- Review actual vs predicted validation chart

### Technical Analysis Tab
- Monitor moving average trends (Bullish/Bearish)
- Check RSI levels for overbought/oversold conditions
- Analyze volatility
- View price action with moving averages

## 💡 How It Works

### Data Collection
- Real-time stock data from Yahoo Finance
- Automatic currency conversion (auto_adjust=True)

### Technical Indicators
- **SMA 20/50**: Simple moving averages for trend detection
- **EMA 20**: Exponential moving average for faster response
- **RSI**: Relative Strength Index for momentum analysis

### Machine Learning Models
- **Linear Regression**: Simple trend-based predictions
- **Random Forest**: Complex pattern recognition with 100 trees
- Models trained on 80% of data, tested on 20%
- RMSE (Root Mean Square Error) for accuracy measurement

### Predictions
- Models predict based on sequential day number (feature engineering)
- Next day prediction uses total days in dataset as input
- 7-day forecast extends prediction forward
- Confidence calculated as `100 - RMSE` (capped at 99%)

## 📊 Supported Stock Symbols

### Pre-configured Symbols
- **Tech**: AAPL, MSFT, GOOGL, NVDA, AMD
- **E-commerce**: AMZN
- **Entertainment**: META, NFLX
- **Crypto**: BTC-USD

### Custom Symbols
Any valid Yahoo Finance ticker symbol works:
- US Stocks: AAPL, GOOGL, TSLA
- International: RELIANCE.NS (India), 0700.HK (Hong Kong)
- Crypto: BTC-USD, ETH-USD
- Forex: EURUSD=X
- Commodities: GC=F (Gold), CL=F (Crude Oil)

## ⚙️ Configuration

### Default Settings
- **Historical Data**: 1 year
- **Compare Stocks**: AAPL (default)
- **Watchlist**: AAPL, MSFT
- **Number of Shares**: 10

### Customization
Edit the sidebar selectbox defaults in the code:
```python
ticker = st.sidebar.selectbox(
    "Stock Symbol",
    ["AAPL", "MSFT", ...],
    index=0  # Default selection
)
```

## 🎯 Key Metrics Explained

### RMSE (Root Mean Square Error)
- Lower is better (closer to 0)
- Measures prediction accuracy
- **RMSE < 5**: Excellent for stocks trading $50-$300

### RSI (Relative Strength Index)
- Range: 0-100
- **RSI > 70**: Overbought (potential sell signal)
- **RSI < 30**: Oversold (potential buy signal)
- **30-70**: Neutral trend

### Confidence Score
- Based on model performance
- Calculated as: `100 - RMSE`
- Capped at 99% maximum
- Higher = better prediction reliability

### SMA Trend
- **SMA20 > SMA50**: Bullish (uptrend)
- **SMA20 ≤ SMA50**: Bearish (downtrend)

## 🔍 Interpretation Guide

### Buy/Sell Signals
- 🟢 **BUY SIGNAL**: Predicted price > current price
- 🔴 **SELL SIGNAL**: Predicted price < current price
- 🟡 **HOLD**: Predicted price ≈ current price

### Trend Indicators
- 📈 **Bullish Trend**: Use for potential entry points
- 📉 **Bearish Trend**: Consider taking profits
- 💎 **Oversold Zone**: Potential bounce opportunity
- ⚠️ **Overbought Zone**: Be cautious of reversals

## 📁 File Structure

```
stock-dashboard/
├── stock_dashboard_simplified.py    # Main application
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'streamlit'"
```bash
pip install streamlit
```

### Error: "Invalid Stock Symbol"
- Check the ticker symbol spelling
- Ensure it's a valid Yahoo Finance symbol
- Try adding country code (.NS, .HK, etc.) for international stocks

### Slow Performance
- Dashboard loads data on each "Analyze Stock" click
- Initial load may take 10-20 seconds
- Larger date ranges take longer
- Use 1-year period for faster results

### Data Not Updating
- Yahoo Finance may have rate limits
- Wait a few minutes before trying again
- Use different stock symbol to test connection

### Missing Data Warning
- "Insufficient data" appears when less than 50 days available
- Select a longer time period
- Some penny stocks have limited historical data

## 📈 Tips for Best Results

1. **Use 1-2 year data** for balanced predictions
2. **Check multiple indicators** - don't rely on single signal
3. **Compare both models** - understand their differences
4. **Monitor volatility** - high volatility = less reliable predictions
5. **Watch RSI levels** - combine with moving averages for confirmation
6. **Review forecasts regularly** - models improve with more data

## ⚠️ Disclaimer

**This is for educational purposes only. Not financial advice.**

- Stock prices are unpredictable
- Past performance ≠ future results
- Machine learning models can be wrong
- Always do your own research
- Consult a financial advisor before trading
- Use risk management (stop-losses, position sizing)

## 🔐 Data Privacy

- No user data is stored
- No API keys required
- All data comes from Yahoo Finance
- Dashboard runs locally on your machine

## 📝 License

This project is open source and available for educational use.

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest improvements
- Add new features
- Optimize code

## 📧 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the indicator explanations
3. Verify data availability on Yahoo Finance

## 🚀 Future Enhancements

Possible additions:
- Portfolio tracking with multiple stocks
- Backtesting historical predictions
- More ML models (LSTM, Prophet, XGBoost)
- Additional technical indicators (Bollinger Bands, MACD)
- Database integration for historical results
- Email alerts for price changes
- Real-time data streaming

## 📚 References

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Yahoo Finance API](https://finance.yahoo.com/)
- [Scikit-Learn ML Guide](https://scikit-learn.org/)
- [Technical Analysis Basics](https://www.investopedia.com/)

---

**Happy Analyzing! 📊📈**

*Last Updated: June 2026*