import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу")
    def open_page(self):
        self.driver.get('https://qa-scooter.praktikum-services.ru/')

    @allure.step("Дождаться загрузки страницы")
    def waiting_for_page_loading(self):
        return WebDriverWait(self.driver, 10).until(EC.url_contains('https://qa-scooter.praktikum-services.ru/'))

    @allure.step("Получить адрес страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Скролл до элемента страницы")
    def scroll_to_element(self, locator):
        elmnt = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", elmnt)

    @allure.step("Дождаться видимости элемента на странице")
    def waiting_for_element_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    @allure.step("Проверка отображения элемента на странице")
    def check_element_visibility(self, locator):
        return self.driver.find_element(*locator).is_displayed()

    @allure.step("Получить текст элемента")
    def text_of_element(self, locator):
        elmnt = self.waiting_for_element_visible(locator)
        return elmnt.text

    @allure.step("Дождаться кликабельности элемента")
    def waiting_for_element_clickable(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))

    @allure.step("Нажать на элемент")
    def click_on_element(self, locator):
        elmnt = self.waiting_for_element_clickable(locator)
        elmnt.click()

    @allure.step("Ввести текст в поле")
    def print_text(self, locator, keys):
        elmnt = self.waiting_for_element_visible(locator)
        elmnt.send_keys(keys)

    @allure.step("Перейти в соседнюю вкладку")
    def switch_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

