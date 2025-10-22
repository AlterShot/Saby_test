import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage


class SabyPage(BasePage):
    CONTACT_TRIANGLE = "//div[@id='wasaby-content']//span[text()='Контакты']"
    CONTACT_MENU_BUTTON = "//div[contains(@class, 'sbisru-Header-ContactsMenu__items')]//a[@href='/contacts']"
    TENSOR_BUTTON = "//div[@id='contacts_clients']//a[@href='https://tensor.ru/']"
    REGION_CHOOSER = "//div[contains(@class, 's-Grid-col')]//span[contains(@class, 'Region-Chooser__text')][1]"
    REGIONAL_MENU = "//div[@name='dialog']"
    KAMCHATKA_OPTION = ("//span[@title='Камчатский край']/span[@class='controls-DecoratorHighlight'"
                        " and contains(text(), '41 Камчатский край')]")
    PARTNER_TEXT = "//div[@class='sbisru-Contacts-List__col-1']//div[contains(@title, 'Saby')]"
    FOOTER_DOWNLOAD_BUTTON = "//a[contains(text(), 'Скачать локальные версии')]"
    WEB_INSTALLER_BUTTON = "//a[@href='https://update.saby.ru/SabyDesktop/master/win32/saby-setup.exe']"

    def __init__(self, driver, logger=None) -> None:
        super().__init__(driver, logger)

    def expand_contact_triangle(self) -> None:
        """Открывает выпадающее меню 'Контакты'"""
        self.click_button(By.XPATH, self.CONTACT_TRIANGLE)

    def open_regional_menu(self) -> None:
        """Открывает меню описания региона"""
        self.click_button(By.XPATH, self.CONTACT_MENU_BUTTON)

    def click_tensor_button(self) -> None:
        """Открывает страницу Tensor в новой вкладке"""
        self.click_button(By.XPATH, self.TENSOR_BUTTON)

    def open_tensor_web_page(self) -> None:
        """Ожидает создания новой вкладки и переключается на нее"""
        self.expand_contact_triangle()
        self.open_regional_menu()
        self.click_tensor_button()
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(1.5) #Явное ожидание, т.к. мой ПК не всегда успевает прогрузить страницу без паузы

    def get_region_chooser_text(self) -> str:
        """Ожидает появления текста в поле 'Регион' и возвращает его"""
        return self.wait_for_visibility(By.XPATH, self.REGION_CHOOSER).text

    def open_region_choice_menu(self) -> None:
        """Открывает меню выбора региона"""
        self.click_button(By.XPATH, self.REGION_CHOOSER)
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.XPATH, self.REGIONAL_MENU))
        )

    def choose_kamchatka(self) -> None:
        """Выбирает Камчатский край в качестве региона"""
        self.click_button(By.XPATH, self.KAMCHATKA_OPTION)

    def find_partner_text(self) -> str:
        """Ищет текст с партнерами компании и возвращает его"""
        return self.wait_for_visibility(By.XPATH, self.PARTNER_TEXT).text

    def point_to_download_and_click(self) -> None:
        """Прокручивает страницу до кнопки со скачиванием файлов и нажимает на нее"""
        self.scroll_to_element(By.XPATH, self.FOOTER_DOWNLOAD_BUTTON)
        self.click_button(By.XPATH, self.FOOTER_DOWNLOAD_BUTTON)

    def start_download(self) -> None:
        """Нажимает на кнопку загрузки нужного файла"""
        self.click_button(By.XPATH, self.WEB_INSTALLER_BUTTON)

    def get_size_text(self) -> str:
        """Возвращает вес файла, указанный на сайте"""
        return self.wait_for_visibility(By.XPATH, self.WEB_INSTALLER_BUTTON).text
