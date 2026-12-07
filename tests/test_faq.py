import allure
import pytest
from data import FAQ_CASES
from page_objects.main_page import MainPage

class TestFaq:
    @allure.title("FAQ: раскрывается ответ «{question}»")
    @pytest.mark.parametrize("index,question,expected_answer", FAQ_CASES)
    def test_faq_answer_matches_question(self, driver, index, question, expected_answer):
        assert MainPage(driver).faq_answer(index) == expected_answer
