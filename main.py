from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pandas as pd
import os

# Set Chrome options
options = webdriver.ChromeOptions()
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")

# Initialize the Chrome driver
driver = webdriver.Chrome(options=options)

# Helper function to click all buttons on the page
def click_all_buttons():
    buttons = driver.find_elements(By.XPATH, '//tbody//button')
    for idx, button in enumerate(buttons, 1):
        try:
            driver.execute_script("arguments[0].scrollIntoView();", button)
            driver.execute_script("arguments[0].click();", button)
            time.sleep(3)  # Allow data to load
            print(f"Button {idx} clicked")
        except Exception as e:
            print(f"Error while clicking button: {e}")

# Helper function to extract and save data
def extract_table_data(section_id, file_name, sheet_name):
    try:
        if section_id == "shareholding":
            elem = driver.find_element(By.XPATH, f'//section[@id="{section_id}"]/div[@id="quarterly-shp"]/div[@class="responsive-holder fill-card-width"]/table[@class="data-table"]')
        else:
            elem = driver.find_element(By.XPATH, f'//section[@id="{section_id}"]/div[@class="responsive-holder fill-card-width"]/table[@class="data-table responsive-text-nowrap"]')

        rows = elem.find_elements(By.TAG_NAME, 'tr')
        columns = [col.text for col in elem.find_elements(By.TAG_NAME, 'th')]
        
        data = []
        for row in rows:
            cols = [col.text for col in row.find_elements(By.TAG_NAME, 'td')]
            if len(cols) == len(columns):
                data.append(cols)
        
        if data:
            df = pd.DataFrame(data, columns=columns)
            mode = 'a' if os.path.exists(file_name) else 'w'
            with pd.ExcelWriter(file_name, mode=mode, engine='openpyxl') as writer:
                df.to_excel(writer, sheet_name=sheet_name, header=True, index=False)
        else:
            print(f"No data found for section {section_id}")
    
    except Exception as e:
        print(f"Error extracting data for {section_id}: {e}")

# Extract ratios separately
def extract_ratios(file_name):
    try:
        
        ratio_elem = driver.find_element(By.XPATH, '//*[@id="top"]/div[3]/div[2]')
        ratios = [row.text for row in ratio_elem.find_elements(By.TAG_NAME, 'ul')][0].split("\n")
        data_dict = {ratios[i]: ratios[i+1] for i in range(0, len(ratios), 2)}
        ratio_df = pd.DataFrame(data_dict)
        with pd.ExcelWriter(file_name, mode='a', engine='openpyxl') as writer:
            ratio_df.to_excel(writer, sheet_name="Ratios", header=True, index=False)
    except Exception as e:
        print(f"Error extracting ratios: {e}")

# Extract and save all sections for a company
def extract_company_data(url, file_name):
    driver.get(url)
    click_all_buttons()
    
    data_sections = ["quarters", "profit-loss", "balance-sheet", "cash-flow", "ratios", "shareholding"]
    for section in data_sections:
        extract_table_data(section, file_name, section)
    
    extract_ratios(file_name)

# Main workflow for multiple companies (peers)
def extract_peer_data(main_url):
    driver.get(main_url)
    file_name = f"{main_url.split('/')[4]}_Financial_Data.xlsx"
    extract_company_data(main_url, file_name)
    
    # Extract peer company links
    peers_links = [a.get_attribute('href') for a in driver.find_elements(By.XPATH, '//*[@id="peers-table-placeholder"]/div[3]/table/tbody//a')]
    
    for peer_url in peers_links:
        if peer_url == main_url:
            print("Data already retrieved for main company.")
            continue
        
        peer_file_name = f"{peer_url.split('/')[4]}_Peers_Data.xlsx"
        extract_company_data(peer_url, peer_file_name)

# Entry point for the script
main_url = 'https://www.screener.in/company/TATAMOTORS/consolidated/'
extract_peer_data(main_url)

print("Data extraction completed.")
driver.quit()
