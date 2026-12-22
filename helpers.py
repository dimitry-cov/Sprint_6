from locators.main_page_locators import MainPageLocators

#Возвращает список из пар (заголовок, панель) для аккордеона
def get_accordion_data():
    return [
    (MainPageLocators.ACCORDION_HEADING_0, MainPageLocators.ACCORDION_PANEL_0),
    (MainPageLocators.ACCORDION_HEADING_1, MainPageLocators.ACCORDION_PANEL_1),
    (MainPageLocators.ACCORDION_HEADING_2, MainPageLocators.ACCORDION_PANEL_2),
    (MainPageLocators.ACCORDION_HEADING_3, MainPageLocators.ACCORDION_PANEL_3),
    (MainPageLocators.ACCORDION_HEADING_4, MainPageLocators.ACCORDION_PANEL_4),
    (MainPageLocators.ACCORDION_HEADING_5, MainPageLocators.ACCORDION_PANEL_5),
    (MainPageLocators.ACCORDION_HEADING_6, MainPageLocators.ACCORDION_PANEL_6),
    (MainPageLocators.ACCORDION_HEADING_7, MainPageLocators.ACCORDION_PANEL_7),
]

#Возвращает список из двух наборов данных для заказа самоката
def get_order_data():
    return [
    {
        "name": "Дмитрий",
        "surname": "Ковалев",
        "address": "Москва, ул. Ленина, 1",
        "metro": "Бульвар Рокоссовского",
        "metro_value": 0,
        "phone": "+79123456789",
        "date": "19.12.2026",
        "period": 0,
        "comment": "Позвонить за полчаса",
    },
    {
        "name": "Анна",
        "surname": "Зырянова",
        "address": "Москва, ул. Пушкина, 2",
        "metro": "Черкизовская",
        "metro_value": 1,
        "phone": "+79987654321",
        "date": "20.12.2026",
        "period": 1,
        "comment": "Домофон не работает",
    },
    ]
