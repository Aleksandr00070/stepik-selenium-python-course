from .base_page import BasePage


class MainPage(BasePage):
    def should_be_login_link(self):
        super().should_be_login_link()
