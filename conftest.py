import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager

from pages.saby_page import SabyPage
from pages.tensor_page import TensorPage
from settings import BASE_URL
from utils.logger import get_logger

logger = get_logger()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == 'call':
        test_name = item.name

        if rep.failed:
            message = ""
            if call.excinfo:
                message = str(call.excinfo.value).split('\n')[0]
            driver = item.funcargs.get('driver', None)
            if driver:
                screenshots_dir = 'screenshots'
                os.makedirs(screenshots_dir, exist_ok=True)
                screenshots_path = os.path.join(screenshots_dir, f"{test_name}.png")
                try:
                    driver.save_screenshot(screenshots_path)
                    logger.error(f"\u274C Провал: {test_name}, ошибка: {message}, скриншот сохранён: {screenshots_path}")
                except Exception as e:
                    logger.error(f"\u274C Провал: {test_name}, ошибка: {message}, не удалось сохранить скриншот: {e}")
            else:
                logger.error(f"\u274C Провал: {test_name}, ошибка: {message}, скриншот не сделан (нет драйвера)")
        elif rep.passed:
            logger.info(f"\u2705 Успех: {test_name}\n" + "-" * 50)

@pytest.fixture(scope="function")
def download_dir(tmp_path):
    return str(tmp_path)

@pytest.fixture(scope="function")
def driver(download_dir):
    options = Options()

    arguments = [
        "--start-maximized",
        "--disable-infobars",
        "--disable-extensions",
        "--disable-gpu",
        "--headless=new"
    ]
    for arg in arguments:
        options.add_argument(arg)

    experimental = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }
    options.add_experimental_option("prefs", experimental)

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    logger.info("Запущен драйвер Chrome")
    yield driver
    driver.quit()
    logger.info("Драйвер Chrome закрыт\n" + "-" * 50)

@pytest.fixture()
def open_web_page(driver):
    logger.info(f"Переход на страницу: {BASE_URL}")
    driver.get(BASE_URL)
    yield

@pytest.fixture()
def saby_page_fix(driver):
    return SabyPage(driver, logger=logger)

@pytest.fixture()
def tensor_page_fix(driver):
    return TensorPage(driver, logger=logger)
