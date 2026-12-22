from selenium.webdriver.common.by import By

class MainPageLocators:
    #Кнопка Заказать в шапке (верхняя)
    ORDER_BUTTON_TOP = (By.XPATH, "//button[text()='Заказать' and not(contains(@class, 'Button_UltraBig'))]")
    #Кнопка Заказать внизу страницы
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//button[contains(@class, 'Button_UltraBig__UU3Lp')]")
    #Вопросы о важном
    ACCORDION_HEADING_0 = (By.ID, "accordion__heading-0")
    ACCORDION_HEADING_1 = (By.ID, "accordion__heading-1")
    ACCORDION_HEADING_2 = (By.ID, "accordion__heading-2")
    ACCORDION_HEADING_3 = (By.ID, "accordion__heading-3")
    ACCORDION_HEADING_4 = (By.ID, "accordion__heading-4")
    ACCORDION_HEADING_5 = (By.ID, "accordion__heading-5")
    ACCORDION_HEADING_6 = (By.ID, "accordion__heading-6")
    ACCORDION_HEADING_7 = (By.ID, "accordion__heading-7")
    #Панели с ответами
    ACCORDION_PANEL_0 = (By.ID, "accordion__panel-0")
    ACCORDION_PANEL_1 = (By.ID, "accordion__panel-1")
    ACCORDION_PANEL_2 = (By.ID, "accordion__panel-2")
    ACCORDION_PANEL_3 = (By.ID, "accordion__panel-3")
    ACCORDION_PANEL_4 = (By.ID, "accordion__panel-4")
    ACCORDION_PANEL_5 = (By.ID, "accordion__panel-5")
    ACCORDION_PANEL_6 = (By.ID, "accordion__panel-6")
    ACCORDION_PANEL_7 = (By.ID, "accordion__panel-7")
    #Логотип Яндекса (ведет на yandex.ru, открывается в новой вкладке)
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")
    #Логотип Самоката (ведет на главную)
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")

