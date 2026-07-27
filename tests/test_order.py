import allure
import pytest

from data import TestData
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:
    @allure.title("Позитивный сценарий заказа")
    @pytest.mark.parametrize(
        "user, click_order_button",
        [
            (TestData.user_1, MainPage.click_on_top_order_button),
            (TestData.user_2, MainPage.click_on_bottom_order_button)
        ]
    )
    def test_order_scooter_with_order_buttons_positive_flow(self, driver, user, click_order_button):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open_main_page()
        main_page.close_banner()
        click_order_button(main_page)
        order_page.fill_first_form(user)
        order_page.fill_second_form(user)
        order_page.confirm_order()
        assert order_page.check_order_done()
        assert TestData.success_message in order_page.get_success_message()