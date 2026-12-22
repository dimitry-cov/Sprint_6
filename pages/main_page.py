from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    def click_order_button_botton(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    def click_accordion_heading(self, index):
        locator = getattr(MainPageLocators, f"ACCORDION_HEADING_{index}")
        self.click_element(locator)

    def get_accordion_panel_text(self, index):
        locator = getattr(MainPageLocators, f"ACCORDION_PANEL_{index}")
        return self.wait_for_element(locator).text

    def is_accordion_panel_visible(self, index):
        locator = getattr(MainPageLocators, f"ACCORDION_PANEL_{index}")
        return self.wait_for_element(locator).is_displayed()

    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)
    