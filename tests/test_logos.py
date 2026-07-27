import allure

from pages.main_page import MainPage


class TestNavigation:
    @allure.title("Нажатие на лого Самокат возвращает на главную страницу")
    def test_click_on_logo_scooter_go_to_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_on_top_order_button()
        main_page.click_on_scooter_logo()
        main_page.waiting_for_page_loading()
        assert main_page.check_main_page_opened()

    @allure.title("Нажатие на лого Яндекса открывает новую вкладку с сайтом Дзена")
    def test_click_on_logo_yandex_go_to_dzen_tab(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_on_yandex_logo()
        main_page.switch_to_dzen_tab()
        current_url = main_page.get_current_url()
        assert "dzen.ru" in current_url