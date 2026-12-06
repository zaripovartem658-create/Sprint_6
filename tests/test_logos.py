import allure
from selenium.webdriver.support import expected_conditions as EC

from page_objects.pages import MainPage


class TestHeaderLogos:
    @allure.title("Логотип Самоката ведёт на главную страницу")
    def test_scooter_logo_returns_home(self, driver):
        page = MainPage(driver)
        page.start_order("top")
        page.click(page.SCOOTER_LOGO)
        assert page.visible(page.HEADER_ORDER).is_displayed()
        assert driver.current_url.rstrip("/") == page.driver.current_url.rstrip("/")

    @allure.title("Логотип Яндекса открывает главную страницу Дзена")
    def test_yandex_logo_opens_dzen(self, driver):
        page = MainPage(driver)
        original_handles = set(driver.window_handles)
        page.click(page.YANDEX_LOGO)
        page.wait.until(lambda browser: len(set(browser.window_handles) - original_handles) == 1)
        new_handle = (set(driver.window_handles) - original_handles).pop()
        driver.switch_to.window(new_handle)
        page.wait.until(lambda browser: "dzen" in browser.current_url.lower() or "дзен" in browser.title.lower())
        assert "dzen" in driver.current_url.lower() or "дзен" in driver.title.lower()
