from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    #Первая часть формы
    def fill_name(self, name):
        self.fill_field(OrderPageLocators.NAME_INPUT, name)

    def fill_surname(self, surname):
        self.fill_field(OrderPageLocators.SURNAME_INPUT, surname)

    def fill_address(self, address):
        self.fill_field(OrderPageLocators.ADDRESS_INPUT, address)

    def fill_phone(self, phone):
        self.fill_field(OrderPageLocators.PHONE_INPUT, phone)

    def select_metro(self, metro_value):
        self.wait.until(EC.element_to_be_clickable(OrderPageLocators.METRO_INPUT)).click()
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "ul.select-search__options")))
        options = self.driver.find_elements(By.CSS_SELECTOR, "button.select-search__option")
        options[int(metro_value)].click()

    def click_next(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    #Вторая часть формы
    def fill_date(self, date):
        date_input = self.wait.until(EC.visibility_of_element_located(OrderPageLocators.DATE_INPUT))
        date_input.clear()
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

    def select_rental_period(self, period_index):
        dropdown = self.wait.until(EC.element_to_be_clickable(OrderPageLocators.RENTAL_PERIOD_DROPDOWN))
        dropdown.click()
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "div.Dropdown-menu")))
        options = self.driver.find_elements(By.CSS_SELECTOR, "div.Dropdown-option")
        options[period_index].click()

    def select_black_color(self):
        self.click_element(OrderPageLocators.BLACK_CHECKBOX)

    def select_grey_color(self):
        self.click_element(OrderPageLocators.GREY_CHECKBOX)

    def fill_comment(self, comment):
        self.fill_field(OrderPageLocators.COMMENT_INPUT, comment)

    def click_back(self):
        self.click_element(OrderPageLocators.BACK_BUTTON)

    def click_order(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    #Модальные окна
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    def is_confirm_modal_visible(self):
        return self.wait_for_element(OrderPageLocators.MODAL_CONFIRM_HEADER).is_displayed()

    def is_order_success_visible(self):
        return self.wait_for_element(OrderPageLocators.ORDER_SUCCESS_HEADER).is_displayed()

    def get_order_number_text(self):
        return self.wait_for_element(OrderPageLocators.ORDER_NUMBER_TEXT).text