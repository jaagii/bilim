import pandas as pd
import os
import pyautogui as pg
import time
import pyperclip as pp
import subprocess
# Load the Excel file
current_folder_path = os.getcwd()
script_folder_path = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_folder_path, 'BilimTimer2.xlsm')
print(file_path)
sheet_name = 'bnew'          # Replace with the sheet name you want to read
firefox_path = "C://Program Files/Mozilla Firefox/firefox.exe"
# Read the Excel file into a DataFrame
df = pd.read_excel(file_path, sheet_name=sheet_name)
pg.hotkey('win', 'd')
subprocess.run(firefox_path) 
time.sleep(5)
pg.keyDown('alt')
pg.press(' ')
pg.press('x')
pg.keyUp('alt')
pg.keyUp('x')
time.sleep(5)
pg.moveTo(700, 80) 
pg.click()
time.sleep(2)
pg.keyDown('ctrl')
pg.press(' ')
pg.press('a')
pg.keyUp('ctrl')
pg.keyUp('a')
pg.typewrite("https://bilimnews.kz/login")
pg.press('enter')
time.sleep(5)
pp.copy("0000000070")
pg.moveTo(700, 480) 
pg.click()
pg.hotkey("ctrl", "v")
time.sleep(3)
pg.moveTo(1200, 480) 
pg.click()
pg.typewrite("123123")
time.sleep(3)
pg.moveTo(960, 590) 
pg.click()
time.sleep(8)

# Loop through each row
for index, row in df.iterrows():
    pg.moveTo(700, 80) 
    pg.click()
    time.sleep(2)
    pg.typewrite("https://bilimnews.kz/")
    pg.press('enter')
    time.sleep(5)
    pg.moveTo(1600, 235) # material qosu -> button
    pg.click()
    time.sleep(8)
    pg.moveTo(350, 440) # bolim -> ddown
    pg.click()
    time.sleep(2)
    pg.moveTo(350, 525) # bolim->janaliktar -> ddown
    pg.click()
    time.sleep(2)    
    pg.moveTo(300, 630) # taqyryp -> input
    pg.click()
    pp.copy(row['Title'])
    pg.hotkey("ctrl", "v")
    time.sleep(2)
    pg.moveTo(350, 850) # content -> textarea
    pg.click()
    time.sleep(1)
    pp.copy(row['Content'])
    pg.hotkey("ctrl", "v")
    time.sleep(5)
    pg.moveTo(50, 850) # out of textarea
    pg.click()
    pg.scroll(-300) # Scrolls down 100 "clicks"
    time.sleep(5)
    pg.moveTo(225, 795) # checkbox
    pg.click()
    time.sleep(2)
    pg.moveTo(600, 880) # file select 1 button
    pg.click()
    time.sleep(2)
    pg.moveTo(520, 60) # file select 2
    pg.click()
    time.sleep(1)   
    pg.typewrite("D:\WebProjects\PROJECTS\BilimNews\pics")
    time.sleep(2)  
    pg.press('enter')
    time.sleep(2)  
    pg.moveTo(400, 520) # file select 3
    pg.click()
    time.sleep(1)   
    file_name = str(row['Id']) + "." + row['Ext']
    pg.typewrite(file_name)     
    pg.press('enter')
    time.sleep(2) 
    pg.moveTo(260, 1000) # save button
    pg.click()
    time.sleep(5) 

    time.sleep(5)
    #print(f"Row {index} data:")
    print(row['Id'])  # Access each row's data as a Series
    # You can access specific columns by name
    # Example: print(row['Column1'])
    


"""
pyautogui.keyDown('alt')
pyautogui.press(' ')
pyautogui.press('x')
pyautogui.keyUp('alt')
"""