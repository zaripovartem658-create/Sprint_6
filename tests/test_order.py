import allure
import pytest

from data import order_cases
from page_objects.pages import MainPage, OrderPage


ORDER_CASES = [
    (entry_point, data)
    for entry_point in ("top", "bottom")
    for data in order_cases()
]


class TestOrder:
    @allure.title("Успешный заказ: кнопка {entry_point}, клиент {data.first_name}")
    @pytest.mark.parametrize("entry_point,data", ORDER_CASES)
    def test_positive_order_flow(self, driver, entry_point, data):
        MainPage(driver).start_order(entry_point)
        order_page = OrderPage(driver)
        order_page.fill_customer(data)
        success = order_page.submit_order(data)
        assert "Заказ оформлен" in success.text
        assert order_page.visible(order_page.CHECK_STATUS).is_displayed()
