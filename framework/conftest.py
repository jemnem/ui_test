import os
import re

import pytest
import allure
from playwright.sync_api import Page, Browser, expect

from framework.config import ADMIN_USERNAME, ADMIN_PASSWORD, BASE_URL


@pytest.fixture(scope="session")
def _logged_page(browser: Browser) -> Page:
    context = browser.new_context()
    page = context.new_page()
    page.goto(f"{BASE_URL}/#/login")
    page.get_by_test_id("login_input_username").fill(ADMIN_USERNAME)
    page.get_by_test_id("login_input_password").fill(ADMIN_PASSWORD)
    page.get_by_test_id("login_btn_submit").click()
    expect(page).to_have_url(re.compile(r"welcome"), timeout=10000)
    yield page
    context.close()


@pytest.fixture
def logged_page(_logged_page: Page) -> Page:
    _logged_page.get_by_test_id("sidebar_menu_welcome").click()
    _logged_page.wait_for_load_state("networkidle")
    yield _logged_page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        page = None
        for fixture_name in ("page", "logged_page"):
            if fixture_name in item.funcargs:
                page = item.funcargs[fixture_name]
                break
        if page and not page.is_closed():
            if report.failed:
                allure.attach(
                    page.screenshot(),
                    name="失败截图",
                    attachment_type=allure.attachment_type.PNG,
                )
            elif report.passed:
                allure.attach(
                    page.screenshot(),
                    name="通过截图",
                    attachment_type=allure.attachment_type.PNG,
                )
