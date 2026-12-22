from selenium.webdriver.common.by import By

class OrderPageLocators:
    ##Первая часть формы
    #Поле "Имя"
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    #Поле "Фамилия"
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    #Поле "Адрес"
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    #Поле "Станции метро" (выпадающий список)
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    #Поле "Телефон"
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    #Кнопка "Далее"
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    #Динамический локатор для станции метро 
    @staticmethod
    def metro_option_by_value(value):
        return (By.XPATH, f"//li[@data-value='{value}']//button")
    #Список метро
    METRO_LIST = (By.XPATH, "//div[contains(@class, 'select-search__select')]")
    ##Вторая часть формы
    #Поле Когда привезти самокат
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    #Поле Срок Аренды
    RENTAL_PERIOD_DROPDOWN = (By.XPATH, "//div[contains(@class, 'Dropdown-placeholder')]")
    #Комментарий для курьера
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    #Цвета самоката
    BLACK_CHECKBOX = (By.ID, "black")
    GREY_CHECKBOX = (By.ID, "grey")
    #Кнопка Назад
    BACK_BUTTON = (By.XPATH, "//button[text()='Назад']")
    #Кнопка Заказать
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']")
    #Динамический локатор срока аренды
    @staticmethod
    def rental_period_option(period_text):
        return (By.XPATH, f"//div[contains(@class, 'Dropdown-option') and text()='{period_text}']")
    #Модальное окно подтверждения заказа
    MODAL_CONFIRM_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]")
    #Кнопка подтверждения Да
    CONFIRM_YES_BUTTON = (By.XPATH, "//button[text()='Да']")
    #Кнопка подтверждения Нет
    CONFIRM_NO_BUTTON = (By.XPATH, "//button[text()='Нет']")
    #Окно Заказ оформлен
    ORDER_SUCCESS_HEADER = (By.XPATH, "//div[contains(@class, 'Order_ModalHeader')]")
    #Номер заказа
    ORDER_NUMBER_TEXT = (By.XPATH, "//div[contains(@class, 'Order_Text')]")
    #Кнопка Посмотреть статус
    VIEW_STATUS_BUTTON = (By.XPATH, "//button[text()='Посмотреть статус']")
    

