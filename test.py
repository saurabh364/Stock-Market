
import pandas as pd 


financials = r"F:\stock-market\Tata_power.xlsx"

# Create a DataFrame to organize the data
df = pd.read_excel(financials)

# Calculate the rankings based on the P/E Ratio, P/B Ratio, ROE, D/E Ratio, and EPS
# Lower P/E and P/B ratios are better, higher ROE and EPS are better, and lower D/E ratio is better

df['P/E Rank'] = df['P/E'].rank(ascending=True)
df['Debt/Eq Rank'] = df['Debt_Eq'].rank(ascending=True)
df['Sales_growth Rank'] = df['Sales_growth'].rank(ascending=False)
df['ROE Rank'] = df['ROE'].rank(ascending=False)
df['Profit_growth Rank'] = df['Profit_growth'].rank(ascending=False)
df['PEG Rank'] = df['PEG'].rank(ascending=True)
df['CMP / Sales Rank'] = df['CMP_Sales'].rank(ascending=True)
df['CMP / FCF Rank'] = df['CMP_FCF'].rank(ascending=True)
df['OPM Rank'] = df['OPM'].rank(ascending=True)
df['EV / EBITDA Rank'] = df['EV_EBITDA'].rank(ascending=True)
df['EPS Rank'] = df['EPS'].rank(ascending=False)


# # Average rank across all metrics
df['Average Rank'] = df[['P/E Rank', 'Debt/Eq Rank', 'Sales_growth Rank', 'ROE Rank', 'Profit_growth Rank','PEG Rank','CMP / Sales Rank','CMP / FCF Rank','OPM Rank','EV / EBITDA Rank','EPS Rank']].mean(axis=1)

# # Sort by the average rank (lowest rank is better)
df = df.sort_values('Average Rank')

# # Display the results
print(df[['Name','Average Rank']])
