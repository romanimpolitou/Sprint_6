import allure
import pytest

from data import TestData
from pages.main_page import MainPage


class TestQuestions:
    @allure.title("Question: {question}")
    @pytest.mark.parametrize("number, question, expected_answer", TestData.questions)
    def test_faq_expand(self, driver, number, question, expected_answer):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.close_banner()
        main_page.click_on_question(number)
        actual_answer = main_page.get_answer(number)

        assert actual_answer == expected_answer, (
            f"Неверный ответ. Ожидалось: '{expected_answer}', "
            f"получено: '{actual_answer}'"
        )