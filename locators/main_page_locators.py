from selenium.webdriver.common.by import By


class MainPageLocators:

    # Кнопки "Заказать":
    top_order_button = (By.XPATH, "//button[contains(@class, 'Button_Button__ra12g') and text()='Заказать']")
    bottom_order_button = (By.XPATH, "(//button[normalize-space() = 'Заказать'])[last()]")

    # Лого:
    logo_scooter = (By.CLASS_NAME, "Header_LogoScooter__3lsAR")
    logo_yandex = (By.CLASS_NAME, "Header_LogoYandex__3TSOI")

    # Вопросы:
    # Сколько это стоит?
    question_cost = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Сколько это стоит? И как оплатить?')]")

    # Хочу сразу несколько самокатов!
    question_many_scooters = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Хочу сразу несколько самокатов! Так можно?')]")

    # Как рассчитывается время?
    question_time = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Как рассчитывается время аренды?')]")

    # Можно ли заказать самокат прямо на сегодня?
    question_today = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Можно ли заказать самокат прямо на сегодня?')]")

    # Можно ли продлить заказ?
    question_extend = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Можно ли продлить заказ или вернуть самокат раньше?')]")

    # Вы привозите зарядку?
    question_charge = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Вы привозите зарядку вместе с самокатом?')]")

    # Можно ли отменить заказ?
    question_cancel = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Можно ли отменить заказ?')]")

    # Я живу за МКАДом
    question_far_location = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Я жизу за МКАДом, привезёте?')]")


    # Ответы:
    # Сколько это стоит?
    answer_cost = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Сколько это стоит? И как оплатить?')]/following-sibling::div[contains(@class, 'accordion__panel')]")

    # Хочу сразу несколько самокатов!
    answer_many_scooters = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Хочу сразу несколько самокатов! Так можно?')]/following-sibling::div[contains(@class, 'accordion__panel')]")

    # Как рассчитывается время?
    answer_time = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Как рассчитывается время аренды?')]/following-sibling::div[contains(@class, 'accordion__panel')]")

    # Можно ли заказать самокат прямо на сегодня?
    answer_today = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Можно ли заказать самокат прямо на сегодня?')]/following-sibling::div[contains(@class, 'accordion__panel')]")

    # Можно ли продлить заказ?
    answer_extend = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Можно ли продлить заказ или вернуть самокат раньше?')]/following-sibling::div[contains(@class, 'accordion__panel')]")

    # Вы привозите зарядку?
    answer_charge = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Вы привозите зарядку вместе с самокатом?')]/following-sibling::div[contains(@class, 'accordion__panel')]")

    # Можно ли отменить заказ?
    answer_cancel = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Можно ли отменить заказ?')]/following-sibling::div[contains(@class, 'accordion__panel')]")

    # Я живу за МКАДом
    answer_far_location = (By.XPATH, ".//div[contains(@class, 'accordion__heading') and contains(., 'Я жизу за МКАДом, привезёте?')]/following-sibling::div[contains(@class, 'accordion__panel')]")


    # Список вопросов:
    questions_list = [
        question_cost,
        question_many_scooters,
        question_time,
        question_today,
        question_extend,
        question_charge,
        question_cancel,
        question_far_location
    ]

    # Список ответов:
    answers_list = [
        answer_cost,
        answer_many_scooters,
        answer_time,
        answer_today,
        answer_extend,
        answer_charge,
        answer_cancel,
        answer_far_location
    ]

    # Кнопка закрытия баннера:
    close_banner_button = (By.ID, "rcc-confirm-button")