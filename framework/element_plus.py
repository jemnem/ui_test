from playwright.sync_api import Page, expect

import allure

from framework.report import take_screenshot


class ElementPlusMixin:
    page: Page

    def expect_success_message(self):
        with allure.step("验证成功提示出现 | 期望: 成功提示可见 | 实际: 检查 .el-message--success"):
            expect(self.page.locator(".el-message--success").first).to_be_visible(timeout=5000)
            take_screenshot(self.page, "成功提示")

    def expect_error_message(self):
        with allure.step("验证错误提示出现 | 期望: 错误提示可见 | 实际: 检查 .el-message--error"):
            expect(self.page.locator(".el-message--error").first).to_be_visible(timeout=5000)
            take_screenshot(self.page, "错误提示")

    def expect_dialog_visible(self):
        with allure.step("验证弹窗出现 | 期望: 弹窗可见 | 实际: 检查 .el-dialog"):
            expect(self.page.locator(".el-dialog").first).to_be_visible(timeout=5000)
            take_screenshot(self.page, "弹窗出现")

    def expect_dialog_hidden(self):
        with allure.step("验证弹窗关闭 | 期望: 弹窗不可见 | 实际: 检查 .el-dialog"):
            expect(self.page.locator(".el-dialog").first).to_be_hidden(timeout=5000)

    def confirm_popover(self):
        with allure.step("确认弹出框"):
            self.page.locator(".el-popconfirm .el-button--primary").first.click()

    def wait_for_table_loaded(self):
        with allure.step("等待表格加载完成"):
            self.page.wait_for_selector(".el-table__body-wrapper", timeout=10000)
            take_screenshot(self.page, "表格加载完成")

    def get_table_row_count(self) -> int:
        return self.page.locator(".el-table__body-wrapper .el-table__row").count()

    def should_table_contain_text(self, text: str):
        expect(
            self.page.locator(".el-table__body-wrapper").locator(f"text={text}")
        ).to_be_visible(timeout=5000)

    def should_drawer_visible(self):
        expect(self.page.locator(".el-drawer")).to_be_visible(timeout=5000)

    def should_drawer_hidden(self):
        expect(self.page.locator(".el-drawer")).to_be_hidden(timeout=5000)

    def switch_el_tab(self, tab_name: str):
        tab = self.page.locator(f".el-tabs__item:has-text('{tab_name}')")
        tab.click()
        self.page.wait_for_timeout(500)
