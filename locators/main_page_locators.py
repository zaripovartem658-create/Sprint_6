from selenium.webdriver.common.by import By

class MainPageLocators:
    FAQ_SECTION = (By.XPATH, "//*[contains(@class,'Home_FAQ')]")
    FAQ_HEADING = (By.XPATH, "//div[@id='accordion__heading-{}']/parent::div")
    FAQ_PANEL = (By.ID, "accordion__panel-{}")
    HEADER_ORDER = (By.XPATH, "//div[contains(@class,'Header_Nav')]/button[normalize-space()='Заказать']")
    BOTTOM_ORDER = (By.XPATH, "//div[contains(@class,'Home_FinishButton')]//button[normalize-space()='Заказать']")
    SCOOTER_LOGO = (By.XPATH, "//a[@href='/' and contains(@class,'Header_LogoScooter')]")
    YANDEX_LOGO = (By.XPATH, "//a[contains(@class,'Header_LogoYandex')]")
    PAGE_HEADING = (By.XPATH, "//*[contains(@class,'Home_Header')]")
