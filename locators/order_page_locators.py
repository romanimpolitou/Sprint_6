from selenium.webdriver.common.by import By


class OrderPageLocators:

    # Первая форма заказа:

    # Имя
    first_name = (By.XPATH, "//input[@placeholder='* Имя']")

    # Фамилия
    last_name = (By.XPATH, "//input[@placeholder='* Фамилия']")

    # Адрес
    address = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")

    # Метро
    station = (By.XPATH, "//input[@placeholder='* Станция метро']")

    # Список станций
    station_list = (By.XPATH, "//div[@class='select-search__select']")

    # Телефон
    phone = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")

    # Кнопка "Далее"
    next_button = (By.XPATH, "//button[text()='Далее']")


    # Вторая форма заказа:

    # Заголовок
    header = (By.XPATH, "//div[text()='Про аренду']") 

    # Дата доставки
    delivery_date = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")

    # Срок аренды
    rent_time = (By.XPATH, "//div[@class='Dropdown-control']")

    # На сутки
    rent_one_day = (By.XPATH, "//div[text()='сутки']")

    # На двое суток
    rent_two_days = (By.XPATH, "//div[text()='двое суток']")

    # Чёрный цвет самоката
    black_scooter = (By.ID, "black")

    # Серый цвет самоката
    grey_scooter = (By.ID, "grey")

    # Комментарий
    comment = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")

    # Кнопка "Заказать"
    order_button = (By.XPATH, "//button[@class='Button_Button__ra12g Button_Middle__1CSJM' and text()='Заказать']")

    # Кнопка "Да"
    yes_button = (By.XPATH, "//button[text()='Да']")

    # Заказ оформлен
    success = (By.XPATH, "//div[text()='Заказ оформлен']")