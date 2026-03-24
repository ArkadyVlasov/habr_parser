import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
URL = 'https://habr.com/ru/all/'

def contains_keywords(text, keywords):
    text_lower = text.lower()
    return any(keyword.lower() in text_lower for keyword in keywords)

def main():
    # Автоматическая установка и запуск ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    driver.get(URL)
    print("Страница загружена, ожидаем появления статей...")
    time.sleep(3)  # дополнительная задержка для подгрузки динамики

    articles = driver.find_elements(By.CLASS_NAME, "tm-articles-list__item")
    print(f"Найдено блоков статей: {len(articles)}")
    if not articles:
        print("Не найдено ни одной статьи. Проверьте HTML в файле debug.html")
        with open("debug.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        driver.quit()
        return

    found = []
    for article in articles:
        try:
            title_elem = article.find_element(By.CLASS_NAME, "tm-title__link")
            title = title_elem.text.strip()
            link = title_elem.get_attribute('href')
        except:
            continue

        try:
            time_elem = article.find_element(By.TAG_NAME, "time")
            date = time_elem.get_attribute('datetime') or time_elem.text.strip()
        except:
            date = ""

        try:
            text_elem = article.find_element(By.CLASS_NAME, "tm-article-snippet__text")
            text = text_elem.text.strip()
        except:
            text = ""

        if contains_keywords(title + ' ' + text, KEYWORDS):
            found.append((date, title, link))

    driver.quit()

    print(f"\nНайдено подходящих статей: {len(found)}")
    for date, title, link in found:
        print(f"{date} - {title} - {link}")

if __name__ == '__main__':
    main()