import yfinance as yf
import pandas as pd
import ta

def analyze_stock(ticker):
    # Download historical data
    data = yf.download(ticker, period="6mo", interval="1d")
    
    # Calculate technical indicators
    data['SMA50'] = data['Close'].rolling(window=50).mean()   # 50-day Simple Moving Average
    data['SMA200'] = data['Close'].rolling(window=200).mean() # 200-day Simple Moving Average
    data['RSI'] = ta.momentum.RSIIndicator(data['Close'], window=14).rsi()  # 14-day RSI
    data['MACD'] = ta.trend.MACD(data['Close']).macd_diff()  # MACD Signal

    # Define thresholds for strength or weakness
    strong_conditions = [
        data['Close'].iloc[-1] > data['SMA50'].iloc[-1],
        data['Close'].iloc[-1] > data['SMA200'].iloc[-1],
        data['RSI'].iloc[-1] > 50,
        data['MACD'].iloc[-1] > 0
    ]
    
    weak_conditions = [
        data['Close'].iloc[-1] < data['SMA50'].iloc[-1],
        data['Close'].iloc[-1] < data['SMA200'].iloc[-1],
        data['RSI'].iloc[-1] < 50,
        data['MACD'].iloc[-1] < 0
    ]
    
    # Assess stock strength
    if all(strong_conditions):
        return f"{ticker} is technically strong."
    elif all(weak_conditions):
        return f"{ticker} is technically weak."
    else:
        return f"{ticker} has mixed technical indicators."

# Example usage:
ticker = "AAPL"  # Replace with your desired stock symbol
result = analyze_stock(ticker)
print(result)
