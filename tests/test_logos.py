import allure
from page_objects.main_page import MainPage

class TestHeaderLogos:
    @allure.title("Логотип Самоката возвращает на главную")
    def test_scooter_logo_returns_home(self, driver):
        page=MainPage(driver); page.start_order("top")
        assert page.return_home_by_logo()

    @allure.title("Логотип Яндекса открывает Дзен")
    def test_yandex_logo_opens_dzen(self, driver):
        assert MainPage(driver).open_dzen()
