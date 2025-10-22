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

    def __init__(self, driver, logger=None) -> None:
        super().__init__(driver, logger)

    def scroll_to_strength_info_block(self) -> None:
        """Прокручивает страницу до блока 'Сила в людях'"""
        self.scroll_to_element(By.XPATH, self.DETAILS_BUTTON)

    def open_more_info_block(self) -> None:
        """Нажимает на кнопку 'Подробнее'"""
        self.click_button(By.XPATH, self.DETAILS_BUTTON)

    def scroll_to_images(self) -> None:
        """Прокручивает страницу до искомых изображений"""
        self.scroll_to_element(By.XPATH, self.IMAGES_BLOCK)

    def wait_strength_block_visible(self) -> None:
        """Ждет, пока блок 'Силы в людях' не станет видимым"""
        try:
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((By.XPATH, self.DETAILS_BUTTON)))
        except TimeoutException:
            msg = "Нужный блок 'Сила в людях' не обнаружен"
            self.logger.error(msg)
            raise TimeoutException(msg)

    def get_strength_text(self) -> str:
        try:
            strength_text = self.wait_for_visibility(By.XPATH, self.POWER_BLOCK_TEXT, timeout=20)
        except StaleElementReferenceException:
            strength_text = self.wait_for_visibility(By.XPATH, self.POWER_BLOCK_TEXT, timeout=20)
        except Exception as e:
            self.logger.error(f"Ошибка при поиске: {e}")
            raise
        return strength_text.text

    def get_image_sizes(self) -> tuple[list, list]:
        """Собирает изображения, получает их длину и ширину"""
        self.scroll_to_images()
        images = self.driver.find_elements(By.XPATH, self.IMAGES_BLOCK)
        widths = [img.get_attribute('width') for img in images]
        heights = [img.get_attribute('height') for img in images]
        self.logger.debug(f"Обнаружено изображений: {len(images)}")
        return widths, heights
