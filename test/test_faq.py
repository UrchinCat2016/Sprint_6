import allure
import pytest

from data import FAQ_CASES
from pages.home_page import HomePage


class TestFAQ:
    @allure.title("Вопрос {number}: открывается соответствующий ответ")
    @pytest.mark.parametrize("number, expected_fragment", FAQ_CASES)
    def test_question_opens_corresponding_answer(self, driver, number, expected_fragment):
        answer = HomePage(driver).faq_answer(number)
        assert expected_fragment in answer
