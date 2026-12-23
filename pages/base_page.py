from allure import step
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @step("Найти элемент")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @step("Найти элементы")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @step("Кликнуть по элементу")
    def click_element(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @step("Заполнить поле")
    def fill_field(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    @step("Дождаться элемента")
    def wait_for_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @step("Дождаться кликабельности")
    def wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @step("Переключиться на новое окно")
    def switch_to_window(self):
        self.wait.until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[1])

    @step("Дождаться URL")
    def wait_for_url(self, url_part):
        self.wait.until(lambda d: url_part in d.current_url)

    @step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url
    
