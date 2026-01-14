import time
import urllib.parse
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def open_maps_search(driver, keyword, location):
    query = f"{keyword} in {location}"
    encoded_query = urllib.parse.quote(query)
    url = f"https://www.google.com/maps/search/{encoded_query}"

    driver.get(url)

    wait = WebDriverWait(driver, 60)
    wait.until(EC.presence_of_element_located((By.XPATH, '//div[@role="feed"]')))
    time.sleep(5)


def scroll_results(driver, scrolls=20):
    wait = WebDriverWait(driver, 30)
    feed = wait.until(EC.presence_of_element_located((By.XPATH, '//div[@role="feed"]')))

    last_height = 0
    for i in range(scrolls):
        driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", feed)
        time.sleep(2)

        new_height = driver.execute_script("return arguments[0].scrollHeight", feed)
        if new_height == last_height:
            break
        last_height = new_height


def collect_business_links(driver):
    time.sleep(3)
    elements = driver.find_elements(By.XPATH, '//a[contains(@href,"/maps/place")]')

    links = []
    for el in elements:
        link = el.get_attribute("href")
        if link and link not in links:
            links.append(link)

    return links
