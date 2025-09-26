from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os, time, glob

download_dir = os.path.expanduser("~/Documents/AutomacaoTestes/Downloads")
os.makedirs(download_dir, exist_ok=True)


opts = webdriver.ChromeOptions()
prefs = {
    "download.default_directory": download_dir,
    "download.prompt_for_download": False,      
    "download.directory_upgrade": True,
    "plugins.always_open_pdf_externally": True  
}
opts.add_experimental_option("prefs", prefs)

driver = webdriver.Chrome(options=opts)
wait = WebDriverWait(driver, 20)

def wait_done(dirpath, timeout=60):
    end = time.time() + timeout
    while time.time() < end:
        if not glob.glob(os.path.join(dirpath, "*.crdownload")):
            files = [f for f in glob.glob(os.path.join(dirpath, "*")) if os.path.isfile(f)]
            if files:
                return max(files, key=os.path.getmtime)
        time.sleep(0.3)

try:
    driver.get("https://ead.unieuro.edu.br/")
    driver.maximize_window()

    wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/nav/div[2]/div[4]/div/span"))).click()
    wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/div/div/section/div/div/div/div/div/form/div[1]/input"))).send_keys("07309050550")
    wait.until(EC.presence_of_element_located((By.XPATH, "/html/body/div[2]/div[2]/div/div/section/div/div/div/div/div/form/div[2]/input"))).send_keys("07309050550")
    wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[2]/div[2]/div/div/section/div/div/div/div/div/form/div[3]/button"))).click()

    wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[4]/div[4]/div[1]/div[2]/div/section/div/div[2]/div/div[2]/div[2]/a/div"))).click()

    
    wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/div[4]/div[5]/div[1]/div[3]/div/section/div/div/div/ul/li[1]/div[2]/ul/li[4]/div/div[2]/div/div[1]"))).click()

    
    arquivo = wait_done(download_dir, timeout=90)
    print("✅ Baixado em:", arquivo if arquivo else download_dir)

finally:
    driver.quit()
