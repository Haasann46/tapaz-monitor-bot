from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from datetime import datetime, timedelta
import re


# ---------- DRIVER ----------

def get_driver():
    options = Options()

    # headless + стабильность
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # ускорение
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--window-size=1920,1080")

    # user-agent
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    )

    # ❗ отключаем картинки, CSS, шрифты
    prefs = {
        "profile.managed_default_content_settings.images": 2,
        "profile.managed_default_content_settings.stylesheets": 2,
        "profile.managed_default_content_settings.fonts": 2,
    }
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(3)  # вместо долгих WebDriverWait

    return driver


# ---------- DATE PARSING ----------

def parse_published_time(text: str) -> datetime | None:
    now = datetime.now()
    text = text.strip()

    if not text:
        return None

    if "Bugün" in text:
        m = re.search(r"(\d{2}):(\d{2})", text)
        if m:
            h, m_ = map(int, m.groups())
            return now.replace(hour=h, minute=m_, second=0, microsecond=0)
        return now

    if "Dünən" in text:
        return now - timedelta(days=1)

    try:
        return datetime.strptime(text, "%d.%m.%Y")
    except ValueError:
        return None


def extract_published_time(driver) -> datetime | None:
    selectors = [
        ".product-info__time",
        ".ad-date",
        ".announcement-date",
        "time",
    ]

    for selector in selectors:
        try:
            el = driver.find_element(By.CSS_SELECTOR, selector)
            parsed = parse_published_time(el.text)
            if parsed:
                return parsed
        except Exception:
            pass

    try:
        body_text = driver.find_element(By.TAG_NAME, "body").text
        for line in body_text.splitlines():
            parsed = parse_published_time(line)
            if parsed:
                return parsed
    except Exception:
        pass

    return None


# ---------- MAIN PARSER ----------

def fetch_latest_ads(category_url: str, limit: int = 6):
    driver = get_driver()
    ads = []

    try:
        # 1️⃣ категория
        driver.get(category_url)

        elements = driver.find_elements(By.CSS_SELECTOR, 'a[href^="/elanlar/"]')

        links = []
        seen = set()

        for el in elements:
            href = el.get_attribute("href")
            if not href:
                continue

            link = "https://tap.az" + href if href.startswith("/") else href
            ad_id = link.rstrip("/").split("/")[-1]

            if not ad_id.isdigit() or ad_id in seen:
                continue

            seen.add(ad_id)
            links.append((ad_id, link))

            if len(links) >= limit:
                break

        # 2️⃣ карточки
        for ad_id, link in links:
            driver.get(link)

            published_at = extract_published_time(driver)

            if not published_at:
                published_at = datetime.now() - timedelta(days=7)

            ads.append({
                "id": ad_id,
                "url": link,
                "published_at": published_at
            })

    finally:
        driver.quit()

    ads.sort(key=lambda x: x["published_at"], reverse=True)
    return ads
