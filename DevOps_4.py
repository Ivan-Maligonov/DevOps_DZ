import time
import winsound
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def play_success():
    winsound.Beep(900, 1000)


def play_beginning():
    duration = 1000
    winsound.Beep(300, duration)
    time.sleep(1)
    winsound.Beep(300, duration)


def main(url):
    browser = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    browser.maximize_window()
    browser.get(url)

    play_beginning()

    while True:
        now = datetime.now()
        now_string = now.strftime("%Y-%m-%d %H:%M:%S")

        browser.refresh()

        WebDriverWait(browser, 20).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        print("--------------------------------")
        print("Время:", now_string)
        print("Страница обновлена")
        print("Заголовок:", browser.title)
        print("URL:", browser.current_url)

        if "mail.ru" in browser.current_url.lower():
            print("Mail.ru открыт успешно!")
            play_success()
        else:
            print("Не удалось открыть Mail.ru")

        time.sleep(10)


if __name__ == "__main__":
    main("https://mail.ru")