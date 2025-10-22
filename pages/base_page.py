import os
import time
import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, logger: logging.Logger = None):
        self.driver = driver
        self.logger = logger or logging.getLogger(__name__)

    def wait_for_click(self, by, locator, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable((by, locator)))
            self.logger.debug(f"Локатор {locator} кликабелен")
            return element
        except TimeoutException:
            msg = f"Локатор {locator} не стал кликабельным"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def wait_for_visibility(self, by, locator, timeout=10):
        try:
            element = WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located((by, locator)))
            self.logger.debug(f"{locator} обнаружен")
            return element
        except TimeoutException:
            msg = f"Локатор {locator} не обнаружен за {timeout} секунд"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def get_page_url(self) -> str:
        url = self.driver.current_url
        self.logger.debug(f"Текущий Url: {url}")
        return url

    def click_button(self, by, locator):
        button = self.wait_for_click(by, locator)
        try:
            ActionChains(self.driver).move_to_element(button).click().perform()
            self.logger.debug(f"Клик по кнопке: {locator}")
        except Exception as e:
            msg = f"Ошибка при клике на кнопку {locator}: {e}"
            self.logger.error(msg)
            raise

    def scroll_to_element(self, by, locator):
        try:
            element = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((by, locator)))
            ActionChains(self.driver).move_to_element(element).perform()
            self.logger.debug(f"Прокрутка к элементу {locator}")
        except TimeoutException:
            msg = f"Не удалось прокрутить страницу до {locator}"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def wait_for_url_change(self, old_url, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(lambda d: d.current_url != old_url)
            self.logger.debug(f"URL сменился с {old_url} на {self.driver.current_url}")
        except TimeoutException:
            msg = f"URL {old_url} остался неизменным"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def title(self) -> str:
        title = self.driver.title
        self.logger.debug(f"Заголовок текущей страницы: {title}")
        return title

    def wait_for_download(self, download_dir, timeout=30):
        start_time = time.time()
        self.logger.debug(f"Ожидание загрузки файла в {download_dir}")
        while True:
            files = [file for file in os.listdir(download_dir) if not (file.endswith(".crdownload")
                     or file.endswith(".tmp"))]

            if files:
                file_downloaded = os.path.join(download_dir, files[0])
                if os.path.exists(file_downloaded) and os.path.getsize(file_downloaded) > 0:
                    time.sleep(0.5)
                    self.logger.debug(f"Файл загружен: {file_downloaded}")
                    return file_downloaded

            if time.time() - start_time > timeout:
                msg = f"Файл не был скачан за {timeout} секунд"
                self.logger.error(msg)
                raise TimeoutException(msg)

            time.sleep(0.5)
