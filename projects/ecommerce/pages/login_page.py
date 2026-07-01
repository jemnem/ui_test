import re

from playwright.sync_api import Page, expect

from framework.base_page import BasePage


class LoginPage(BasePage):
    path = "/login"

    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = self.locator_by_test_id("login_input_username")
        self.password_input = self.locator_by_test_id("login_input_password")
        self.submit_btn = self.locator_by_test_id("login_btn_submit")

    def login(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.submit_btn.click()

    def should_navigate_to_welcome(self):
        expect(self.page).to_have_url(re.compile(r"welcome"), timeout=10000)

    def should_stay_on_login_page(self):
        expect(self.page).to_have_url(re.compile(r"login"), timeout=5000)

    def should_show_form_validation(self):
        expect(self.page.locator(".el-form-item__error").first).to_be_visible(timeout=3000)
