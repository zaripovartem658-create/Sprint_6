import allure
import pytest
from data import order_cases
from page_objects.main_page import MainPage
from page_objects.order_page import OrderPage

ORDER_CASES=[(entry,data) for entry in ("top","bottom") for data in order_cases()]
class TestOrder:
    @allure.title("Успешный заказ: {entry_point}, клиент {data.first_name}")
    @pytest.mark.parametrize("entry_point,data", ORDER_CASES)
    def test_positive_order_flow(self, driver, entry_point, data):
        MainPage(driver).start_order(entry_point)
        page=OrderPage(driver); page.fill_customer(data)
        assert "Заказ оформлен" in page.submit_order(data)
        assert page.success_status_visible()
