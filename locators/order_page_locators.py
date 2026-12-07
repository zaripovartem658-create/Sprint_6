from selenium.webdriver.common.by import By

class OrderPageLocators:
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
