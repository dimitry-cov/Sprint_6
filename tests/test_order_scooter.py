import pytest
from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage
from pages.order_page import OrderPage
from constants import BASE_URL, DZEN_URL
from helpers import get_order_data

@pytest.mark.parametrize("order_data", get_order_data())
def test_order_scooter(driver, order_data):
    main_page = MainPage(driver)
    order_page = OrderPage(driver)
    #Нажимаем Заказать (верхняя кнопка)
    main_page.click_order_button_top()
    #Заполняем первую часть формы
    order_page.fill_name(order_data["name"])
    order_page.fill_surname(order_data["surname"])
    order_page.fill_address(order_data["address"])
    order_page.select_metro(order_data["metro_value"])
    order_page.fill_phone(order_data["phone"])
    order_page.click_next()
    #Заполняем вторую часть формы
    order_page.fill_date(order_data["date"])
    order_page.select_rental_period(order_data["period"])
    order_page.select_black_color()
    order_page.fill_comment(order_data["comment"])
    order_page.click_order()
    #Подтверждаем заказ
    order_page.confirm_order()
    #Проверяем, что заказ оформлен
    assert order_page.is_order_success_visible()
    #Проверяем логотип Самокат (переход на главную)
    main_page.click_scooter_logo()
    assert BASE_URL in driver.current_url
    #Проверяем логотип Яндекса (новое окно - Дзен)
    main_page.click_yandex_logo()
    WebDriverWait(driver, 10).until(lambda d: len(d.window_handles) > 1)
    driver.switch_to.window(driver.window_handles[1])
    WebDriverWait(driver, 10).until(lambda d: DZEN_URL in d.current_url)
    assert DZEN_URL in driver.current_url
