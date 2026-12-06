import allure
import pytest

from data import FAQ_CASES
from page_objects.pages import MainPage


class TestFaq:
    @allure.title("FAQ: раскрывается ответ на вопрос «{question}»")
    @pytest.mark.parametrize("index,question,expected_answer", FAQ_CASES)
    def test_faq_answer_matches_question(self, driver, index, question, expected_answer):
        page = MainPage(driver)
        answer = page.expand_faq(index)
        assert answer.text == expected_answer
