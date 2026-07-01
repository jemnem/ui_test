import pytest
import allure
from playwright.sync_api import expect

from projects.ecommerce.pages.login_page import LoginPage


@allure.feature("登录")
@pytest.mark.login
class TestLogin:

    @allure.story("正常登录")
    @allure.title("管理员登录成功")
    def test_login_success(self, login_page: LoginPage):
        with allure.step("1. 导航到登录页 | 期望: 登录页可见 | 实际: 打开 /login"):
            login_page.navigate()
        with allure.step("2. 输入管理员账号密码并点击登录 | 期望: 跳转到首页 | 实际: URL 包含 welcome"):
            login_page.login("admin", "admin123")
            login_page.should_navigate_to_welcome()

    @allure.story("正常登录")
    @allure.title("普通用户登录成功")
    def test_login_with_common_user(self, login_page: LoginPage):
        with allure.step("1. 导航到登录页 | 期望: 登录页可见 | 实际: 打开 /login"):
            login_page.navigate()
        with allure.step("2. 输入普通用户账号密码并点击登录 | 期望: 跳转到首页 | 实际: URL 包含 welcome"):
            login_page.login("common", "admin123")
            login_page.should_navigate_to_welcome()

    @allure.story("页面元素")
    @allure.title("登录页元素可见性检查")
    def test_login_page_elements_visible(self, login_page: LoginPage):
        with allure.step("1. 导航到登录页"):
            login_page.navigate()
        with allure.step("2. 验证账号输入框可见 | 期望: 可见 | 实际: 元素存在且可见"):
            expect(login_page.username_input).to_be_visible()
        with allure.step("3. 验证密码输入框可见 | 期望: 可见 | 实际: 元素存在且可见"):
            expect(login_page.password_input).to_be_visible()
        with allure.step("4. 验证登录按钮可见 | 期望: 可见 | 实际: 元素存在且可见"):
            expect(login_page.submit_btn).to_be_visible()
