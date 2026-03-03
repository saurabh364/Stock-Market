from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import pandas as pd
import os

# Set Chrome options
options = webdriver.ChromeOptions()
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")

# Initialize the Chrome driver with options
driver = webdriver.Chrome(options=options)
user_input = 'https://www.screener.in/company/TATAMOTORS/consolidated/'
file_name = user_input.split('/')[4]
main_file = f"{file_name}_Finaicial_Data.xlsx"
# Open the webpage
driver.get(user_input)
buttons = driver.find_elements(By.XPATH, '//tbody//button')
button_click_count = 0

# Click all buttons
for button in buttons:
    try:
        driver.execute_script("arguments[0].scrollIntoView();", button)
        driver.execute_script("arguments[0].click();", button)
        time.sleep(3)  # Wait for the data to expand after the button click
        button_click_count += 1
        print(f"Button {button_click_count} clicked")
    except Exception as e:
        print(f"Error while clicking button: {e}")

data = ["quarters","profit-loss","balance-sheet",'cash-flow',"ratios","shareholding"]
for dt in data :
    table = []
    if dt == "shareholding":
        elem = driver.find_element(By.XPATH, f'//section[@id="{dt}"]/div[@id="quarterly-shp"]/div[@class="responsive-holder fill-card-width"]/table[@class="data-table"]')
    else:
        elem = driver.find_element(By.XPATH, f'//section[@id="{dt}"]/div[@class="responsive-holder fill-card-width"]/table[@class="data-table responsive-text-nowrap"]')
    rows = elem.find_elements(By.TAG_NAME, 'tr')
    columns = elem.find_elements(By.TAG_NAME, 'th')
    schema = [col.text for col in columns]
    for row in rows:
        cols = row.find_elements(By.TAG_NAME, 'td')
        cols_data = [col.text for col in cols]
        if len(cols_data) == len(schema):
            table.append(cols_data)
        else:
            print(f"Skipping row with {len(cols_data)} columns (expected {len(schema)} columns)")

    if table:
        df = pd.DataFrame(data=table, columns=schema)

            # Append the data to the Excel file
        if os.path.exists(main_file):
            with pd.ExcelWriter(main_file, mode='a', engine='openpyxl') as writer:
                    df.to_excel(writer, sheet_name=dt, header=True, index=False)
        else:
            df.to_excel(main_file, index=False)
    else:
        print(f"No valid data found for section {dt}")
# all ratios        
ratio_elem = driver.find_element(By.XPATH, '//*[@id="top"]/div[3]/div[2]')
ratio_rows = ratio_elem.find_elements(By.TAG_NAME, 'ul')
for row in ratio_rows :
    list = row.text.split("\n")
    break
ratio_df = pd.DataFrame(list)
with pd.ExcelWriter(main_file, mode='a', engine='openpyxl') as writer:
    ratio_df.to_excel(writer, sheet_name = "Ratios", header=True, index=False)
tables = []
# Process each table and flatten its content
for i in range(1, 5):  # Assuming you want to get the 1st to the 4th table
    table_elem = driver.find_element(By.XPATH, f'//*[@id="profit-loss"]/div[4]/table[{i}]')
    
    # Retrieve text and split based on rows and columns
    table_data = table_elem.text.splitlines()  # Split by lines instead of "Years"

    # Flatten rows and pair items
    flat_table_data = []
    for line in table_data:
        flat_table_data.extend(line.split())  # Splits each row into individual elements

    # Create dictionary by pairing items
    data_dict = {flat_table_data[j]: flat_table_data[j + 1] for j in range(0, len(flat_table_data) - 1, 2)}

    # Convert dictionary to DataFrame and save to Excel
    dfg = pd.DataFrame([data_dict])
with pd.ExcelWriter(main_file, mode='a', engine='openpyxl') as writer:
    dfg.to_excel(writer, sheet_name="Growth-index", header=True, index=False)











# Peers companys data
peers_link =[] 
links = driver.find_element(By.XPATH,'//*[@id="peers-table-placeholder"]/div[3]/table/tbody')
links_url = links.find_elements(By.TAG_NAME, 'a')
for i, link in enumerate(links_url):
    link_ur = link.get_attribute('href')
    peers_link.append(link_ur)
print(peers_link)
for i in peers_link:   
    if i == user_input:
        print("already data retrive")
    else:
        driver.get(i)
        file_name = i.split('/')[4]
        Peer_file = f"{file_name}_Peers_Data.xlsx"
        buttons = driver.find_elements(By.XPATH, '//tbody//button')
        button_click_count = 0

        # Click all buttons
        for button in buttons:
            try:
                driver.execute_script("arguments[0].scrollIntoView();", button)
                driver.execute_script("arguments[0].click();", button)
                time.sleep(3)  # Wait for the data to expand after the button click
                button_click_count += 1
                print(f"Button {button_click_count} clicked")
            except Exception as e:
                print(f"Error while clicking button: {e}")

        data = ["quarters","profit-loss","balance-sheet",'cash-flow',"ratios","shareholding"]
        for dt in data :
            table = []
            if dt == "shareholding":
                elem = driver.find_element(By.XPATH, f'//section[@id="{dt}"]/div[@id="quarterly-shp"]/div[@class="responsive-holder fill-card-width"]/table[@class="data-table"]')
            else:
                elem = driver.find_element(By.XPATH, f'//section[@id="{dt}"]/div[@class="responsive-holder fill-card-width"]/table[@class="data-table responsive-text-nowrap"]')
            rows = elem.find_elements(By.TAG_NAME, 'tr')
            columns = elem.find_elements(By.TAG_NAME, 'th')
            schema = [col.text for col in columns]
            for row in rows:
                cols = row.find_elements(By.TAG_NAME, 'td')
                cols_data = [col.text for col in cols]
                if len(cols_data) == len(schema):
                    table.append(cols_data)
                else:
                    print(f"Skipping row with {len(cols_data)} columns (expected {len(schema)} columns)")

            if table:
                df = pd.DataFrame(data=table, columns=schema)

                    # Append the data to the Excel file
                if os.path.exists(Peer_file):
                    with pd.ExcelWriter(Peer_file, mode='a', engine='openpyxl') as writer:
                            df.to_excel(writer, sheet_name=dt, header=True, index=False)
                else:
                    df.to_excel(Peer_file, index=False)
            else:
                print(f"No valid data found for section {dt}")
        # all ratios        
        ratio_elem = driver.find_element(By.XPATH, '//*[@id="top"]/div[3]/div[2]')
        ratio_rows = ratio_elem.find_elements(By.TAG_NAME, 'ul')
        for row in ratio_rows :
            list = row.text.split("\n")
            break
        ratio_df = pd.DataFrame(list)
        with pd.ExcelWriter(Peer_file, mode='a', engine='openpyxl') as writer:
            ratio_df.to_excel(writer, sheet_name = "Ratios", header=True, index=False)
        tables = []
        for i in range(1, 5):  # Assuming you want to get the 1st to the 4th table
            table_elem = driver.find_element(By.XPATH, f'//*[@id="profit-loss"]/div[4]/table[{i}]')
            tables.append(table_elem.text.split("Years"))
        data_dict = {table[i]: table[i+1] for i in range(0, len(table), 2)}    
        dfg = pd.DataFrame([data_dict])    
        with pd.ExcelWriter(Peer_file, mode='a', engine='openpyxl') as writer:
            dfg.to_excel(writer, sheet_name = "Growth-index", header=True, index=False)
            
    
print(f"Total buttons clicked: {button_click_count}")
driver.quit()
