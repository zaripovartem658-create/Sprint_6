from __future__ import annotations

from selenium.webdriver.common.by import By\nfrom selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://qa-scooter.praktikum-services.ru/"


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def scroll_to(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        return element


class MainPage(BasePage):
    FAQ_SECTION = (By.XPATH, "//*[contains(@class,'Home_FAQ')]")
    FAQ_HEADING = (By.XPATH, "//div[@id='accordion__heading-{}']/parent::div")
    FAQ_PANEL = (By.ID, "accordion__panel-{}")
    HEADER_ORDER = (By.XPATH, "//div[contains(@class,'Header_Nav')]/button[normalize-space()='Заказать']")
    BOTTOM_ORDER = (By.XPATH, "//div[contains(@class,'Home_FinishButton')]//button[normalize-space()='Заказать']")
    SCOOTER_LOGO = (By.XPATH, "//a[@href='/' and contains(@class,'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class,'Header_LogoYandex')]")
    PAGE_HEADING = (By.XPATH, "//*[contains(@class,'Home_Header')]")

    def open(self):
        self.driver.get(BASE_URL)
        self.visible(self.HEADER_ORDER)

    def expand_faq(self, index: int):
        self.scroll_to(self.FAQ_SECTION)
        self.click((self.FAQ_HEADING[0], self.FAQ_HEADING[1].format(index)))
        return self.visible((self.FAQ_PANEL[0], self.FAQ_PANEL[1].format(index)))

    def start_order(self, entry_point: str):
        locator = self.HEADER_ORDER if entry_point == "top" else self.BOTTOM_ORDER
        self.scroll_to(locator)
        self.click(locator)


class OrderPage(BasePage):
    FIRST_NAME = (By.XPATH, "//input[@placeholder='* Имя']")
    LAST_NAME = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO = (By.XPATH, "//input[@placeholder='* Станция метро']")
    METRO_SUGGESTION = (By.CSS_SELECTOR, "li.select-search__row")
    PHONE = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT = (By.XPATH, "//button[normalize-space()='Далее']")
    RENTAL_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.XPATH, "//*[normalize-space()='* Срок аренды']")
    RENTAL_OPTION = (By.XPATH, "//div[contains(@class,'Dropdown-menu')]//div[normalize-space()='{}']")
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]//button[normalize-space()='Заказать']")
    CONFIRM = (By.XPATH, "//button[normalize-space()='Да']")
    SUCCESS_HEADER = (By.XPATH, "//div[contains(@class,'Order_ModalHeader')]")
    CHECK_STATUS = (By.XPATH, "//button[normalize-space()='Посмотреть статус']")

    def _fill(self, locator, value: str):
        field = self.visible(locator)
        field.clear()
        field.send_keys(value)

    def fill_customer(self, data):
        self._fill(self.FIRST_NAME, data.first_name)
        self._fill(self.LAST_NAME, data.last_name)
        self._fill(self.ADDRESS, data.address)
        self._fill(self.METRO, data.metro)
        self.click(self.METRO_SUGGESTION)
        self._fill(self.PHONE, data.phone)
        self.click(self.NEXT)
        self.visible(self.RENTAL_DATE)

    def submit_order(self, data):
        self._fill(self.RENTAL_DATE, data.delivery_date)\n        self.visible(self.RENTAL_DATE).send_keys(Keys.ESCAPE)
        self.click(self.RENTAL_PERIOD)
        option = (self.RENTAL_OPTION[0], self.RENTAL_OPTION[1].format(data.rental_period))
        self.click(option)
        self.click((By.ID, data.color))
        self._fill(self.COMMENT, data.comment)
        self.click(self.ORDER_BUTTON)
        self.click(self.CONFIRM)
        return self.visible(self.SUCCESS_HEADER)


