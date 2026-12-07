from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from locators.order_page_locators import OrderPageLocators as L
from page_objects.base_page import BasePage

class OrderPage(BasePage):
    def _fill(self, locator, value):
        field = self.visible(locator)
        field.clear()
        field.send_keys(value)

    def fill_customer(self, data):
        for locator, value in ((L.FIRST_NAME,data.first_name),(L.LAST_NAME,data.last_name),(L.ADDRESS,data.address),(L.METRO,data.metro)):
            self._fill(locator, value)
        self.click(L.METRO_SUGGESTION)
        self._fill(L.PHONE, data.phone)
        self.click(L.NEXT)
        self.visible(L.RENTAL_DATE)

    def submit_order(self, data):
        self._fill(L.RENTAL_DATE, data.delivery_date)
        self.visible(L.RENTAL_DATE).send_keys(Keys.ESCAPE)
        self.click(L.RENTAL_PERIOD)
        self.click((L.RENTAL_OPTION[0], L.RENTAL_OPTION[1].format(data.rental_period)))
        self.click((By.ID, data.color))
        self._fill(L.COMMENT, data.comment)
        self.click(L.ORDER_BUTTON)
        self.click(L.CONFIRM)
        return self.visible(L.SUCCESS_HEADER).text

    def success_status_visible(self):
        return self.visible(L.CHECK_STATUS).is_displayed()
