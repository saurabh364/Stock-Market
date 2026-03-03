import yfinance as yf
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Function to fetch financial data from Yahoo Finance
def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    # Fetch relevant financial data
    info = stock.info
    return {
        'Revenue Growth': info.get('revenueGrowth', 0),
        'EPS': info.get('trailingEps', 0),
        'P/E Ratio': info.get('trailingPE', 0),
        'D/E Ratio': info.get('debtToEquity', 0),
        'ROE': info.get('returnOnEquity', 0),
        'Market Value': info.get('marketCap', 0)
    }

# List of company tickers (including the company and its peers)
companies = ['VEDL.NS', 'COALINDIA.NS', 'NMDC.NS']  # Replace with actual tickers of the company and its peers

# Create a DataFrame to store company data
company_data = []

for ticker in companies:
    data = get_stock_data(ticker)
    data['Company'] = ticker
    company_data.append(data)

# Convert list of data to DataFrame
df = pd.DataFrame(company_data)

# Exclude the 'Company' column when calculating peer group averages
peer_averages = df.drop(columns=['Company']).mean()

# Function to compare company to peers and calculate score
def compare_to_peers(row, peer_averages):
    score = 0
    # Compare each metric to the peer average and assign points if above peer average
    score += 1 if row['Revenue Growth'] > peer_averages['Revenue Growth'] else 0
    score += 1 if row['EPS'] > peer_averages['EPS'] else 0
    score += 1 if row['P/E Ratio'] < peer_averages['P/E Ratio'] else 0  # Lower P/E is better
    score += 1 if row['D/E Ratio'] < peer_averages['D/E Ratio'] else 0  # Lower D/E is better
    score += 1 if row['ROE'] > peer_averages['ROE'] else 0
    score += 1 if row['Market Value'] > peer_averages['Market Value'] else 0
    return score

# Apply the comparison function to each company and assign scores
df['Score'] = df.apply(lambda row: compare_to_peers(row, peer_averages), axis=1)

# Classify performance as 'Good' or 'Bad' based on the score
df['Performance'] = df['Score'].apply(lambda x: 'Good' if x > (len(peer_averages) / 2) else 'Bad')

# Display the results
print(df[['Company', 'Score', 'Performance']])






import yfinance as yf
import pandas as pd

# Function to fetch historical financial data from Yahoo Finance
def get_historical_data(ticker, start_date="2015-01-01", end_date="2024-07-01"):
    stock = yf.Ticker(ticker)
    # Fetch historical financial data (e.g., Revenue, EPS)
    hist = stock.history(start=start_date, end=end_date)
    info = stock.info
    return {
        'Revenue Growth': info.get('revenueGrowth', 0),
        'EPS Growth': info.get('earningsGrowth', 0),
        'ROE': info.get('returnOnEquity', 0),
        'D/E Ratio': info.get('debtToEquity', 0),
        'Market Value': info.get('marketCap', 0),
        '5-Year EPS Growth': info.get('fiveYearAvgEarningsGrowth', 0),
        'Ticker': ticker
    }

# List of companies (the target company and peers)
companies = ['IRFC.NS', 'PFC.BO', 'TFCILTD.NS']  # Replace with the actual tickers

# Create a DataFrame to store historical data for each company
company_data = []

for ticker in companies:
    data = get_historical_data(ticker)
    company_data.append(data)

# Convert the list of data into a DataFrame
df = pd.DataFrame(company_data)
print(df)
# Calculate peer averages
peer_averages = df.drop(columns=['Ticker']).mean()

# Function to compare company performance over time with peers
def compare_growth_to_peers(row, peer_averages):
    score = 0
    # Compare each growth metric to the peer average, give points if above peer average
    score += 1 if row['Revenue Growth'] > peer_averages['Revenue Growth'] else 0
    score += 1 if row['EPS Growth'] > peer_averages['EPS Growth'] else 0
    score += 1 if row['ROE'] > peer_averages['ROE'] else 0
    score += 1 if row['D/E Ratio'] < peer_averages['D/E Ratio'] else 0  # Lower D/E Ratio is better
    score += 1 if row['5-Year EPS Growth'] > peer_averages['5-Year EPS Growth'] else 0
    score += 1 if row['Market Value'] > peer_averages['Market Value'] else 0
    return score

# Apply the comparison function to each company
df['Score'] = df.apply(lambda row: compare_growth_to_peers(row, peer_averages), axis=1)

# Define a threshold to decide if the company is getting stronger or not
df['Strength'] = df['Score'].apply(lambda x: 'Stronger' if x > (len(peer_averages) / 2) else 'Weaker')

# Display results
print(df[['Ticker', 'Score', 'Strength']])


# import yfinance as yf
# import pandas as pd

# # Fetch financial data from Yahoo Finance
# def fetch_data(ticker):
#     # Fetch balance sheet, income statement, and cash flow
#     stock = yf.Ticker(ticker)
    
#     # Get financials
#     balance_sheet = stock.balance_sheet.T
#     income_statement = stock.financials.T
#     cashflow_statement = stock.cashflow.T
#     stock_history = stock.history(period='5y')  # 5 years of historical stock data

#     # Merge into a single DataFrame
#     financial_data = pd.concat([balance_sheet, income_statement, cashflow_statement], axis=1)
    
#     # Check column names to inspect what's available
#     print("Available financial data columns:", financial_data.columns)

#     financial_data.fillna(0, inplace=True)  # Fill missing values with 0 for simplicity
#     return financial_data, stock_history

# # Preprocessing: Features extraction and data preparation
# def prepare_data(financial_data, stock_history):
#     # Check available columns
#     print("Available columns in financial_data:", financial_data.columns)

#     # Replace 'Total Liab' with the correct column name based on available data
#     financial_features = ['Total Assets', 'Total Liabilities', 'Net Income', 'Total Revenue', 'Free Cash Flow', 'Operating Income']
    
#     # Check if these columns are present in the financial data
#     available_features = [feature for feature in financial_features if feature in financial_data.columns]
#     print("Using available financial features:", available_features)

#     # Use only available features to avoid KeyError
#     financial_data = financial_data[available_features].fillna(0)

#     # Ensure that dates match for stock history and financial data
#     stock_history = stock_history.resample('Q').last()  # Quarterly data to match financial reports
#     data = financial_data.merge(stock_history[['Label']], left_index=True, right_index=True, how='inner')
    
#     return data

# if __name__ == "__main__":
#     # Choose a company ticker (e.g., Apple 'AAPL', Microsoft 'MSFT')
#     ticker = 'AAPL'
    
#     # Step 1: Fetch financial data
#     financial_data, stock_history = fetch_data(ticker)
    
#     # Step 2: Label the data based on stock performance (you should implement this)
#     # stock_history = label_data(stock_history)  # Add your logic to label the data

#     # Step 3: Prepare the data for the model
#     data = prepare_data(financial_data, stock_history)

#     # Continue with your model building process

