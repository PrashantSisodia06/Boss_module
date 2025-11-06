from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.chrome.options import Options
import time

# Open the browser and load the game
driver = webdriver.Chrome()
driver.get("https://remote-204-8888.dnapps.in/mobile_projects/mumbaimafia/mumbaimafia_html5_sandbox/MyApp/app.index.html?_s=IHtuLiJxSzZ5JDBPYwB65CVDyIRIRx54oEd3lVs2SBw%3D%0A&_uid=gg%3A114489646219354155585")

wait = WebDriverWait(driver, 40)

# Step 1: Click on "DONS"
dons = wait.until(EC.presence_of_element_located((By.XPATH, "(//a[normalize-space()='DONS'])[1]")))
dons.click()
print("Clicked DONS")

# Step 2: Select a boss
try :
    don_selection = wait.until(EC.presence_of_element_located((By.XPATH, "(//a[@id='ext-xbutton-64'])[1]")))
    don_selection.click()
    print("Selected a boss")
except Exception as e:
    print(f"Boss already in fight or some other error: {e}")

# Step 3: Click 'Alright!' if it appears
alright_button = driver.find_elements(By.XPATH, "(//a[normalize-space()='Alright!'])[1]")
if alright_button:
    alright_button[0].click()
    print("Clicked 'Alright!' confirmation")


# Step 4: Start clicking FIGHT
click_count = 0
retry_count = 0
max_retries = 10 # Try for 10 seconds before giving up
while retry_count < max_retries:
    try:
        fight_button = driver.find_element(By.XPATH, "//a[contains(@class, 'doitbutton')]")

        if fight_button.is_displayed() and fight_button.is_enabled():
            fight_button.click()
            click_count += 1
            retry_count = 0  # Reset retry count after success
            print(f"Fighting... (click {click_count})")
            time.sleep(1)
        else:
            print("FIGHT button found but not clickable. Retrying...")
            retry_count += 1
            time.sleep(1)

    except (NoSuchElementException, StaleElementReferenceException):
        print("FIGHT button not found. Retrying...")
        retry_count += 1
        time.sleep(1)

print(f"✅ Fight completed in {click_count} clicks.")
driver.save_screenshot("final_state.png")
