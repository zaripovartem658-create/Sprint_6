from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class BasePage:
    def __init__(self, driver, timeout=15):
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self._wait.until(EC.element_to_be_clickable(locator)).click()

    def visible(self, locator):
        return self._wait.until(EC.visibility_of_element_located(locator))

    def scroll_to(self, locator):
        element = self._wait.until(EC.presence_of_element_located(locator))
        self._driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        return element

    def navigate(self, url):
        self._driver.get(url)

    def current_url(self):
        return self._driver.current_url

    def open_new_window_and_switch(self, locator):
        old = set(self._driver.window_handles)
        self.click(locator)
        self._wait.until(lambda d: len(set(d.window_handles) - old) == 1)
        self._driver.switch_to.window((set(self._driver.window_handles) - old).pop())

    def wait_for_url_part(self, text):
        self._wait.until(lambda d: text in d.current_url.lower())
