import yfinance as yf
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Function to fetch financial data from Yahoo Finance
def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    # Fetch relevant financial data
    info = stock.info
    return {
        'Revenue Growth': info.get('revenueGrowth', 0),  # in percentage
        'EPS': info.get('trailingEps', 0),              # EPS (Trailing Twelve Months)
        'P/E Ratio': info.get('trailingPE', 0),         # P/E Ratio
        'D/E Ratio': info.get('debtToEquity', 0),       # Debt to Equity Ratio
        'ROE': info.get('returnOnEquity', 0),           # Return on Equity (Trailing Twelve Months)
        'Market Value': info.get('marketCap', 0)        # Market Capitalization (in dollars)
    }

# List of company tickers
companies = ['VEDL.NS', 'COALINDIA.NS', 'NMDC.NS']  # Replace with any tickers

# Create a DataFrame to store company data
company_data = []

for ticker in companies:
    data = get_stock_data(ticker)
    data['Company'] = ticker
    company_data.append(data)

# Convert list of data to DataFrame
df = pd.DataFrame(company_data)

# Normalize the financial metrics (min-max scaling)
scaler = MinMaxScaler()
df[['Revenue Growth', 'EPS', 'P/E Ratio', 'D/E Ratio', 'ROE', 'Market Value']] = scaler.fit_transform(df[['Revenue Growth', 'EPS', 'P/E Ratio', 'D/E Ratio', 'ROE', 'Market Value']])

# Define weights for each factor
weights = {
    'Revenue Growth': 0.25,
    'EPS': 0.20,
    'P/E Ratio': 0.15,
    'D/E Ratio': 0.10,
    'ROE': 0.20,
    'Market Value': 0.10
}

# Calculate final score for each company
df['Score'] = (df['Revenue Growth'] * weights['Revenue Growth'] +
               df['EPS'] * weights['EPS'] +
               df['P/E Ratio'] * weights['P/E Ratio'] +
               df['D/E Ratio'] * weights['D/E Ratio'] +
               df['ROE'] * weights['ROE'] +
               df['Market Value'] * weights['Market Value'])

# Sort companies by score
df = df.sort_values(by='Score', ascending=False)

# Display the results
print(df[['Company', 'Score']])
