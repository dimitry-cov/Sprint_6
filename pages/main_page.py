from allure import step
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @step("Нажать кнопку Заказать вверху")
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    @step("Нажать кнопку Заказать внизу")
    def click_order_button_botton(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @step("Нажать на заголовок аккордеона")
    def click_accordion_heading(self, index):
        locator = getattr(MainPageLocators, f"ACCORDION_HEADING_{index}")
        self.click_element(locator)

    @step("Нажать текст панели аккордеона")
    def get_accordion_panel_text(self, index):
        locator = getattr(MainPageLocators, f"ACCORDION_PANEL_{index}")
        return self.wait_for_element(locator).text

    @step("Проверить, что панель аккордеона видна")
    def is_accordion_panel_visible(self, index):
        locator = getattr(MainPageLocators, f"ACCORDION_PANEL_{index}")
        return self.wait_for_element(locator).is_displayed()

    @step("Нажать на логотип Яндекс")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    @step("Нажать на логотип Самокат")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)
    