import time
import random
import os
from datetime import datetime

from scraper.browser import create_driver
from scraper.maps_scraper import open_maps_search, scroll_results, collect_business_links
from scraper.extractor import extract_business_data
from utils.excel_manager import save_to_excel


# ✅ BLUE OVERLAY FUNCTION (must be before use)
def add_scraping_overlay(driver):
    driver.execute_script("""
    let old = document.getElementById("scrapeOverlay");
    if (old) old.remove();

    let overlay = document.createElement("div");
    overlay.id = "scrapeOverlay";
    overlay.style.position = "fixed";
    overlay.style.top = "0";
    overlay.style.left = "0";
    overlay.style.width = "100%";
    overlay.style.height = "100%";
    overlay.style.background = "rgba(0, 102, 255, 0.10)";
    overlay.style.zIndex = "999999";
    overlay.style.pointerEvents = "none";

    overlay.innerHTML = `
    <div style="
        position:fixed;
        top:12px;
        right:12px;
        background:#0066ff;
        color:white;
        padding:12px 18px;
        font-size:16px;
        border-radius:10px;
        font-family:Arial;
        box-shadow:0 0 12px rgba(0,0,0,0.3);
    ">
        🔵 SCRAPING MODE ACTIVE
    </div>
    `;

    document.body.appendChild(overlay);
    """)
    

print("\n=== BUSINESS LEAD COLLECTOR (LEARNING MODE) ===\n")

keyword = input("Enter business type: ").strip()
location = input("Enter location: ").strip()

# ✅ CREATE DRIVER (this was missing in your code)
driver = create_driver()

all_data = []

try:
    print("[INFO] Opening Google Maps search...")
    open_maps_search(driver, keyword, location)

    # ✅ add overlay AFTER maps loads
    add_scraping_overlay(driver)

    print("[INFO] Scrolling results...")
    scroll_results(driver, scrolls=5)

    print("[INFO] Collecting business links...")
    links = collect_business_links(driver)

    print(f"[INFO] Total found: {len(links)}")
    print("[INFO] Scraping only first 5 businesses...\n")

    for i, link in enumerate(links[:5], start=1):
        print(f"[{i}/5] Scraping business")
        driver.get(link)
        time.sleep(random.uniform(1.5, 2.5))

        data = extract_business_data(driver)
        data["keyword"] = keyword
        data["location"] = location

        all_data.append(data)

    # ✅ new Excel file each run
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_path = f"data/leads_{timestamp}.xlsx"

    save_to_excel(all_data, file_path)

    abs_path = os.path.abspath(file_path)
    os.startfile(abs_path)

    print("\n[SUCCESS] Scraping completed. Excel opened.")

finally:
    driver.quit()
