import pandas as pd 

file = r"C:\Users\Gaw24S1206\Desktop\revenue\Web scrapping\TATAMOTORS_Finaicial_Data.xlsx"
excel_file= pd.ExcelFile(file)
sheet_names=excel_file.sheet_names
excel_data = pd.read_excel(file, sheet_name=None)

sheet1 = excel_data.get('Sheet1')
profit_loss = excel_data.get('profit-loss')
balance_sheet = excel_data.get('balance-sheet')
cash_flow = excel_data.get('cash-flow')
ratios = excel_data.get('ratios')
shareholding = excel_data.get('shareholding')
Ratios1 = excel_data.get('Ratios1')
Growth_index = excel_data.get('Growth-index')
list_table = ['sheet1','profit_loss','balance_sheet','cash_flow','ratios','shareholding','Ratios1','shareholding','Ratios1','Growth_index']
for i in list_table:
    df = globals()[i]
    df.rename(columns= {df.columns[0]:'category'}, inplace=True)
print(balance_sheet)



