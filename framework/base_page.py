import allure
from playwright.sync_api import Page, Locator

from framework.config import BASE_URL
from framework.report import take_screenshot


class BasePage:
    path: str = ""
    menu_path: list[str] = []

    def __init__(self, page: Page):
        self.page = page

    def navigate(self):
        with allure.step(f"导航到页面: {self.path or self.menu_path}"):
            if self.menu_path:
                self._navigate_by_menu(self.menu_path)
            elif self.path:
                self.page.goto(f"{BASE_URL}/#{self.path}")
            take_screenshot(self.page, "导航后")

    def _navigate_by_menu(self, menu_ids: list[str]):
        for menu_id in menu_ids:
            with allure.step(f"点击菜单: {menu_id}"):
                locator = self.locator_by_test_id(menu_id)
                locator.wait_for(state="visible", timeout=10000)
                locator.click()
        self.page.wait_for_load_state("networkidle")

    def locator_by_test_id(self, test_id: str) -> Locator:
        return self.page.get_by_test_id(test_id)

    def locator_by_test_id_prefix(self, prefix: str) -> Locator:
        return self.page.locator(f'[data-testid^="{prefix}"]')

    def row_locator(self, prefix: str, row_id: int) -> Locator:
        return self.page.locator(f'[data-testid="{prefix}_{row_id}"]')

    def click_by_test_id(self, test_id: str):
        with allure.step(f"点击元素: {test_id}"):
            self.locator_by_test_id(test_id).click()

    def fill_by_test_id(self, test_id: str, value: str):
        with allure.step(f"输入文本: {test_id} = '{value}'"):
            locator = self.locator_by_test_id(test_id)
            tag = locator.evaluate("el => el.tagName.toLowerCase()")
            if tag == "div":
                inner_input = locator.locator("input").first
                if inner_input.count() > 0:
                    inner_input.fill(value)
                    return
            locator.fill(value)

    def fill_number_by_test_id(self, test_id: str, value: str):
        with allure.step(f"输入数值: {test_id} = {value}"):
            locator = self.locator_by_test_id(test_id)
            inner_input = locator.locator("input").first
            inner_input.click()
            inner_input.fill("")
            inner_input.fill(value)

    def select_option_by_test_id(self, test_id: str, value: str):
        with allure.step(f"选择选项: {test_id} = {value}"):
            self.locator_by_test_id(test_id).select_option(value)

    def get_text_by_test_id(self, test_id: str) -> str:
        return self.locator_by_test_id(test_id).inner_text()

    def first_row(self, prefix: str) -> Locator:
        return self.locator_by_test_id_prefix(prefix).first
