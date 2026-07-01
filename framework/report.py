import allure
from playwright.sync_api import Page


def take_screenshot(page: Page, name: str = "screenshot"):
    allure.attach(
        page.screenshot(),
        name=name,
        attachment_type=allure.attachment_type.PNG,
    )


def step(action: str, expected: str = "", actual: str = ""):
    title = action
    if expected:
        title += f" | 期望: {expected}"
    if actual:
        title += f" | 实际: {actual}"
    return allure.step(title)
