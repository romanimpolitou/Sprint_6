import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from constants import Url


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть главную страницу")
    def open_page(self):
        self.driver.get(Url.MAIN_PAGE_URL)

    @allure.step("Дождаться загрузки страницы")
    def waiting_for_page_loading(self):
        return WebDriverWait(self.driver, 10).until(EC.url_contains(Url.MAIN_PAGE_URL))

    @allure.step("Получить адрес страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Скролл до элемента страницы")
    def scroll_to_element(self, locator):
        elmnt = self.waiting_for_element_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", elmnt)

    @allure.step("Дождаться видимости элемента на странице")
    def waiting_for_element_visible(self, locator, timeout = 10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Проверка отображения элемента на странице")
    def check_element_visibility(self, locator):
        elmnt = self.waiting_for_element_visible(locator)
        return elmnt.is_displayed()

    @allure.step("Получить текст элемента")
    def text_of_element(self, locator):
        elmnt = self.waiting_for_element_visible(locator)
        return elmnt.text

    @allure.step("Дождаться кликабельности элемента")
    def waiting_for_element_clickable(self, locator, timeout = 10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    @allure.step("Нажать на элемент")
    def click_on_element(self, locator, timeout = 10):
        elmnt = self.waiting_for_element_clickable(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", elmnt)
        elmnt.click()

    @allure.step("Ввести текст в поле")
    def print_text(self, locator, keys, timeout = 10):
        elmnt = self.waiting_for_element_visible(locator, timeout)
        elmnt.send_keys(keys)

    @allure.step("Найти элементы")
    def find_elements(self, locator, timeout = 10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Перейти в соседнюю вкладку")
    def switch_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    @allure.step("Дождаться, что URL содержит: {url}")
    def waiting_for_url_contains(self, url, timeout = 10):
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.url_contains(url))

