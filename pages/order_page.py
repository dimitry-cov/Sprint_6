from allure import step
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    #Первая часть формы
    @step("Заполнить имя")
    def fill_name(self, name):
        self.fill_field(OrderPageLocators.NAME_INPUT, name)

    @step("Заполнить фамилию")
    def fill_surname(self, surname):
        self.fill_field(OrderPageLocators.SURNAME_INPUT, surname)

    @step("Заполнить адрес")
    def fill_address(self, address):
        self.fill_field(OrderPageLocators.ADDRESS_INPUT, address)

    @step("Заполнить телефон")
    def fill_phone(self, phone):
        self.fill_field(OrderPageLocators.PHONE_INPUT, phone)

    @step("Выбрать станцию метро")
    def select_metro(self, metro_value):
        self.wait_for_clickable(OrderPageLocators.METRO_INPUT).click()
        self.wait_for_element((By.CSS_SELECTOR, "ul.select-search__options"))
        options = self.find_elements((By.CSS_SELECTOR, "button.select-search__option"))
        options[int(metro_value)].click()

    @step("Нажать далее")
    def click_next(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    #Вторая часть формы
    @step("Заполнить дату")
    def fill_date(self, date):
        date_input = self.wait_for_element(OrderPageLocators.DATE_INPUT)
        date_input.clear()
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

    @step("Выбрать срок аренды")
    def select_rental_period(self, period_index):
        self.wait_for_clickable(OrderPageLocators.RENTAL_PERIOD_DROPDOWN).click()
        self.wait_for_element((By.CSS_SELECTOR, "div.Dropdown-menu"))
        options = self.find_elements((By.CSS_SELECTOR, "div.Dropdown-option"))
        options[period_index].click()

    @step("Выбрать черный цвет")
    def select_black_color(self):
        self.click_element(OrderPageLocators.BLACK_CHECKBOX)

    @step("Выбрать серый цвет")
    def select_grey_color(self):
        self.click_element(OrderPageLocators.GREY_CHECKBOX)

    @step("Заполнить комментарий")
    def fill_comment(self, comment):
        self.fill_field(OrderPageLocators.COMMENT_INPUT, comment)

    @step("Нажать Назад")
    def click_back(self):
        self.click_element(OrderPageLocators.BACK_BUTTON)

    @step("Нажать Заказать")
    def click_order(self):
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    #Модальные окна
    @step("Подтвердить заказ")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    @step("Проверить, что модалка подтверждения видна")
    def is_confirm_modal_visible(self):
        return self.wait_for_element(OrderPageLocators.MODAL_CONFIRM_HEADER).is_displayed()

    @step("Проверить, что заказ оформлен")
    def is_order_success_visible(self):
        return self.wait_for_element(OrderPageLocators.ORDER_SUCCESS_HEADER).is_displayed()

    @step("Получить номер заказа")
    def get_order_number_text(self):
        return self.wait_for_element(OrderPageLocators.ORDER_NUMBER_TEXT).text
    