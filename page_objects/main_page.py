from config import BASE_URL, HOME_PATH
from locators.main_page_locators import MainPageLocators as L
from page_objects.base_page import BasePage

class MainPage(BasePage):
    def open(self):
        self.navigate(BASE_URL + HOME_PATH)
        self.visible(L.HEADER_ORDER)

    def faq_answer(self, index):
        self.scroll_to(L.FAQ_SECTION)
        self.click((L.FAQ_HEADING[0], L.FAQ_HEADING[1].format(index)))
        return self.visible((L.FAQ_PANEL[0], L.FAQ_PANEL[1].format(index))).text

    def start_order(self, entry_point):
        loc = L.HEADER_ORDER if entry_point == "top" else L.BOTTOM_ORDER
        self.scroll_to(loc)
        self.click(loc)

    def return_home_by_logo(self):
        self.click(L.SCOOTER_LOGO)
        self.visible(L.HEADER_ORDER)
        return self.current_url().rstrip("/") == (BASE_URL + HOME_PATH).rstrip("/")

    def open_dzen(self):
        self.open_new_window_and_switch(L.YANDEX_LOGO)
        self.wait_for_url_part("dzen")
        return "dzen" in self.current_url().lower()

