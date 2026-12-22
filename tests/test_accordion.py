import pytest
from pages.main_page import MainPage
from locators.main_page_locators import MainPageLocators
from helpers import get_accordion_data

class TestAccordion:
    @pytest.mark.parametrize("heading, panel", get_accordion_data())
    def test_accordion_expand(self, driver, heading, panel):
        main_page = MainPage(driver)
        main_page.click_element(heading)
        assert main_page.wait_for_element(panel).is_displayed()
