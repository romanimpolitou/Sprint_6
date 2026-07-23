import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class OrderPage(BasePage):

    @allure.step("Выбрать станцию")
    def choose_station(self, station_name):
        self.print_text(OrderPageLocators.station, station_name)
        self.waiting_for_element_visible(OrderPageLocators.station_list)
        stations = self.driver.find_elements(*OrderPageLocators.station_list)
        stations[0].click()

    @allure.step("Выбрать срок аренды")
    def choose_rent_time(self, period_name):
        period_locators = {
            "сутки": OrderPageLocators.rent_one_day,
            "двое суток": OrderPageLocators.rent_two_days
        }
        self.click_on_element(OrderPageLocators.rent_time)
        self.click_on_element(period_locators[period_name])

    @allure.step("Выбрать цвет самоката")
    def choose_color(self, color_name):
        color_locators = {
            "black": OrderPageLocators.black_scooter,
            "grey": OrderPageLocators.grey_scooter
        }
        self.click_on_element(color_locators[color_name])

    @allure.step("Заполнить первую форму: Для кого самокат")
    def fill_first_form(self, data):
        self.waiting_for_element_visible(OrderPageLocators.first_name)
        self.print_text(OrderPageLocators.first_name, data["first_name"])
        self.print_text(OrderPageLocators.last_name, data["last_name"])
        self.print_text(OrderPageLocators.address, data["address"])
        self.choose_station(data["station"])
        self.print_text(OrderPageLocators.phone, data["phone"])
        self.click_on_element(OrderPageLocators.next_button)

    @allure.step("Заполнить вторую форму: Про аренду")
    def fill_second_form(self, data):
        self.print_text(OrderPageLocators.delivery_date, data["delivery_date"])
        self.click_on_element(OrderPageLocators.header)
        self.choose_rent_time(data["rent_time"])
        self.choose_color(data["scooter_color"])
        self.print_text(OrderPageLocators.comment, data["comment"])
        self.click_on_element(OrderPageLocators.order_button)

    @allure.step("Подтвердить заказ: нажать Да")
    def confirm_order(self):
        self.click_on_element(OrderPageLocators.yes_button)

    @allure.step("Проверить, что заказ оформлен")
    def check_order_done(self):
        return self.check_element_visibility(OrderPageLocators.success)

    @allure.step("Получить текст сообщения об успешном заказе")
    def get_success_message(self):
        wait = WebDriverWait(self.driver, 10)  # создаём wait локально
        el = wait.until(EC.visibility_of_element_located(OrderPageLocators.success))
        return el.text