import os
import time
import logging

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, logger: logging.Logger = None) -> None:
        self.driver = driver
        self.logger = logger or logging.getLogger(__name__)

    def wait_for_click(self, by, locator, timeout=10) -> WebElement:
        """
        Ожидает, пока элемент станет кликабельным и возвращает его
        :param by: стратегия поиска элемента
        :param locator: локатор элемента
        :param timeout: максимальное время ожидания в секундах
        :return: найденный кликабельный элемент
        :raises TimeoutException: если элемент не стал кликабельным
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((by, locator))
            )
            self.logger.debug(f"Локатор {locator} кликабелен")
            return element
        except TimeoutException:
            msg = f"Локатор {locator} не стал кликабельным"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def wait_for_visibility(self, by, locator, timeout=10)-> WebElement:
        """
        Ожидает видимости элемента на странице
        :param by: стратегия поиска элемента
        :param locator: локатор элемента
        :param timeout: максимальное время ожидания в секундах
        :return: видимый элемент
        :raises TimeoutException: если элемент не стал видимым
        """
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, locator))
            )
            self.logger.debug(f"{locator} обнаружен")
            return element
        except TimeoutException:
            msg = f"Локатор {locator} не обнаружен за {timeout} секунд"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def get_page_url(self) -> str:
        """Возвращает URL текущей страницы"""
        url = self.driver.current_url
        self.logger.debug(f"Текущий Url: {url}")
        return url

    def click_button(self, by, locator) -> None:
        """
        Нажимает на элемент, не обязательно имеющий тег <button>
        :param by: стратегия поиска элемента
        :param locator: локатор элемента
        :return: None
        """
        button = self.wait_for_click(by, locator)
        try:
            ActionChains(self.driver).move_to_element(button).click().perform()
            self.logger.debug(f"Клик по кнопке: {locator}")
        except Exception as e:
            msg = f"Ошибка при клике на кнопку {locator}: {e}"
            self.logger.error(msg)
            raise

    def scroll_to_element(self, by, locator) -> None:
        """
        Прокручивает страницу до искомого элемента
        :param by: стратегия поиска элемента
        :param locator: локатор элемента
        :return: None
        :raises TimeoutException: если прокрутка не удалась
        """
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((by, locator))
            )
            ActionChains(self.driver).move_to_element(element).perform()
            self.logger.debug(f"Прокрутка к элементу {locator}")
        except TimeoutException:
            msg = f"Не удалось прокрутить страницу до {locator}"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def wait_for_url_change(self, old_url, timeout=10) -> None:
        """
        Ожидает изменения URL страницы
        :param old_url: URL, который должен измениться
        :param timeout: Максимальное время ожидания в секундах
        :return: None
        :raises TimeoutException: если URL не был изменен
        """
        try:
            WebDriverWait(self.driver, timeout).until(lambda d: d.current_url != old_url)
            self.logger.debug(f"URL сменился с {old_url} на {self.driver.current_url}")
        except TimeoutException:
            msg = f"URL {old_url} остался неизменным"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def title(self) -> str:
        """Возвращает заголовок текущей страницы"""
        title = self.driver.title
        self.logger.debug(f"Заголовок текущей страницы: {title}")
        return title

    def wait_for_download(self, download_dir, timeout=30) -> str:
        """
        Ожидает, пока файл скачается в указанную директорию
        :param download_dir: путь к директории загрузки
        :param timeout: максимальное время ожидания в секундах
        :return: загруженный файл
        :raises TimeoutException: если файл не был загружен за указанное время
        """
        start_time = time.time()
        self.logger.debug(f"Ожидание загрузки файла в {download_dir}")
        while True:
            files = [
                file for file in os.listdir(download_dir)
                if not (file.endswith(".crdownload") or file.endswith(".tmp"))
            ]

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
