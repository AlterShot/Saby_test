import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage


class SabyPage(BasePage):
    CONTACT_TRIANGLE = "//div[@id='wasaby-content']//span[text()='Контакты']"
    CONTACT_MENU_BUTTON = "//a[@href='/contacts']"
    TENSOR_BUTTON = "//div[@id='contacts_clients']//a[@href='https://tensor.ru/']"
    REGION_CHOOSER = "//div[contains(@class, 's-Grid-col')]//span[contains(@class, 'Region-Chooser__text')][1]"
    REGIONAL_MENU = "//div[@name='dialog']"
    KAMCHATKA_OPTION = ("//span[@title='Камчатский край']/span[@class='controls-DecoratorHighlight'"
                        " and contains(text(), '41 Камчатский край')]")
    PARTNER_TEXT = "//div[@class='sbisru-Contacts-List__col-1']//div[contains(@title, 'Saby')]"
    FOOTER_DOWNLOAD_BUTTON = "//a[contains(text(), 'Скачать локальные версии')]"
    WEB_INSTALLER_BUTTON = "//a[@href='https://update.saby.ru/SabyDesktop/master/win32/saby-setup.exe']"

    def __init__(self, driver, logger=None):
        super().__init__(driver, logger)

    def open_contact_menu(self):
        self.click_button(By.XPATH, self.CONTACT_TRIANGLE)

    def open_regional_menu(self):
        self.click_button(By.XPATH, self.CONTACT_MENU_BUTTON)

    def click_tensor_button(self):
        self.click_button(By.XPATH, self.TENSOR_BUTTON)

    def open_tensor_web_page(self):
        self.open_contact_menu()
        self.open_regional_menu()
        self.click_tensor_button()
        WebDriverWait(self.driver, 10).until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[-1])
        time.sleep(1.5)

    def get_region_chooser_text(self):
        return self.wait_for_visibility(By.XPATH, self.REGION_CHOOSER).text

    def open_region_menu(self):
        self.click_button(By.XPATH, self.REGION_CHOOSER)
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.REGIONAL_MENU)))

    def choose_kamchatka(self):
        self.click_button(By.XPATH, self.KAMCHATKA_OPTION)

    def find_partner_text(self):
        return self.wait_for_visibility(By.XPATH, self.PARTNER_TEXT).text

    def point_to_download_and_click(self):
        self.scroll_to_element(By.XPATH, self.FOOTER_DOWNLOAD_BUTTON)
        self.click_button(By.XPATH, self.FOOTER_DOWNLOAD_BUTTON)

    def start_download(self):
        self.click_button(By.XPATH, self.WEB_INSTALLER_BUTTON)

    def get_size_text(self):
        return self.wait_for_visibility(By.XPATH, self.WEB_INSTALLER_BUTTON).text
