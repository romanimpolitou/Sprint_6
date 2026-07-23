import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from constants import Url

class MainPage(BasePage):

    @allure.step("Нажать на верхнюю кнопку Заказать")
    def click_on_top_order_button(self):
        self.click_on_element(MainPageLocators.top_order_button)

    @allure.step("Нажать на нижнюю кнопку Заказать")
    def click_on_bottom_order_button(self):
        self.scroll_to_element(MainPageLocators.bottom_order_button)
        self.waiting_for_element_clickable(MainPageLocators.bottom_order_button)
        self.click_on_element(MainPageLocators.bottom_order_button)

    @allure.step("Нажать на лого Самоката")
    def click_on_scooter_logo(self):
        self.click_on_element(MainPageLocators.logo_scooter)

    @allure.step("Нажать на лого Яндекса")
    def click_on_yandex_logo(self):
        self.click_on_element(MainPageLocators.logo_yandex)

    @allure.step("Нажать на вопрос")
    def click_on_question(self, question_number):
        self.scroll_to_element(MainPageLocators.questions_list[question_number])
        self.waiting_for_element_clickable(MainPageLocators.questions_list[question_number])
        self.click_on_element(MainPageLocators.questions_list[question_number])

    @allure.step("Посмотреть ответ на вопрос")
    def get_answer(self, answer_number):
        self.waiting_for_element_clickable(MainPageLocators.answers_list[answer_number])
        return self.text_of_element(MainPageLocators.answers_list[answer_number])

    @allure.step("Открыть главную страницу")
    def open_main_page(self):
        self.open_page()

    @allure.step("Проверить, что главная страница открыта")
    def check_main_page_opened(self):
        return self.get_current_url() == Url.MAIN_PAGE_URL

    @allure.step("Переключиться на вкладку с сайтом Дзен")
    def switch_to_dzen_tab(self):
        self.switch_tab()
        WebDriverWait(self.driver, 10).until(EC.url_contains(Url.DZEN_URL))

    @allure.step("Закрыть баннер")
    def close_banner(self):
        if self.check_element_visibility(MainPageLocators.close_banner_button):
            self.click_on_element(MainPageLocators.close_banner_button)