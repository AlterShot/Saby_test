from selenium.common import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class TensorPage(BasePage):
    DETAILS_BUTTON = "//div[@id='container']//p[contains(@class, 'tensor')]//a[@href='/about']"
    INFO_BLOCK = "//div[@class='tensor_ru-Index__block4-content tensor_ru-Index__card']"
    WORK_BLOCK = "//div[@class='tensor_ru-container tensor_ru-section tensor_ru-About__block3']"
    IMAGES_BLOCK = f"{WORK_BLOCK}//div[@class='s-Grid-container']//img"
    POWER_BLOCK_TEXT = "//div[@class='tensor_ru-Index__block4-bg']//p[contains(text(), 'Сила')]"

    def __init__(self, driver, logger=None):
        super().__init__(driver, logger)

    def see_strength_info_block(self):
        self.scroll_to_element(By.XPATH, self.DETAILS_BUTTON)

    def open_info_block(self):
        self.click_button(By.XPATH, self.DETAILS_BUTTON)

    def scroll_to_images(self):
        self.scroll_to_element(By.XPATH, self.IMAGES_BLOCK)

    def wait_strength_block_visible(self):
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.DETAILS_BUTTON)))
        except TimeoutException:
            msg = "Нужный блок 'Сила в людях' не обнаружен"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def get_strength_text(self):
        try:
            strength_text = self.wait_for_visibility(By.XPATH, self.POWER_BLOCK_TEXT, timeout=20)
            if strength_text:
                return strength_text.text
        except StaleElementReferenceException:
            strength_text = self.wait_for_visibility(By.XPATH, self.POWER_BLOCK_TEXT, timeout=20)
            if strength_text:
                return strength_text.text
            else:
                msg = f"Не удалось найти {self.POWER_BLOCK_TEXT}"
                self.logger.error(msg)
                raise ValueError(msg)
        except Exception as e:
            self.logger.error(f"Ошибка при поиске: {e}")
            raise

    def check_images(self):
        self.scroll_to_images()
        images = self.driver.find_elements(By.XPATH, self.IMAGES_BLOCK)
        widths = []
        heights = []
        for img in images:
            width = img.get_attribute('width')
            height = img.get_attribute('height')
            widths.append(width)
            heights.append(height)

        self.logger.debug(f"Обнаружено изображений: {len(images)}")
        return widths, heights
