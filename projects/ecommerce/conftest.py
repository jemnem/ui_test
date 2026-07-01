import pytest
from playwright.sync_api import Page, Browser, BrowserContext

from projects.ecommerce.pages.login_page import LoginPage


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture(scope="session")
def logged_context(browser: Browser) -> BrowserContext:
    context = browser.new_context()
    context.set_default_navigation_timeout(60000)
    context.set_default_timeout(60000)
    page = context.new_page()
    page.set_default_navigation_timeout(60000)
    page.set_default_timeout(60000)
    page.goto("http://localhost:8848/#/login")
    page.get_by_test_id("login_input_username").fill("admin")
    page.get_by_test_id("login_input_password").fill("admin123")
    page.get_by_test_id("login_btn_submit").click()
    page.wait_for_url("**/welcome**")
    yield context
    context.close()


@pytest.fixture
def logged_page(logged_context: BrowserContext) -> Page:
    page = logged_context.new_page()
    page.goto("http://localhost:8848/#/welcome")
    yield page
    page.close()
