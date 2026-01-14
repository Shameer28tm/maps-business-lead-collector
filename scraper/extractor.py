from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def extract_business_data(driver):
    wait = WebDriverWait(driver, 20)

    # Ensure business page loaded
    try:
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))
    except:
        return {}

    def safe(xpath):
        try:
            return driver.find_element(By.XPATH, xpath).text
        except:
            return ""

    return {
        "name": safe('//h1'),
        "address": safe('//button[@data-item-id="address"]//div[contains(@class,"fontBodyMedium")]'),
        "phone": safe('//button[contains(@data-item-id,"phone")]//div[contains(@class,"fontBodyMedium")]'),
        "website": safe('//a[@data-item-id="authority"]//div[contains(@class,"fontBodyMedium")]'),
        "rating": safe('//div[@role="img" and contains(@aria-label,"stars")]')
    }
