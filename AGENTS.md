# Playwright UI Automation Testing Guide

## 1. Project Architecture

```
ui_automation_test/
├── framework/              # Core framework layer (DO NOT modify)
│   ├── base_page.py       # Base page class
│   ├── element_plus.py    # Element Plus wrapper
│   ├── data_factory.py    # Data factory
│   ├── config.py          # Configuration
│   ├── conftest.py        # Core fixtures
│   └── report.py          # Reporting utilities
├── projects/              # Project layer (all test code goes here)
│   └── ecommerce/         # E-commerce project
│       ├── pages/         # Page Object layer
│       ├── data/          # Test data layer
│       ├── tests/         # Test case layer
│       └── conftest.py    # Project fixtures
└── reports/               # Test reports
```

**Key principles:**
- ✅ All test code MUST be written under the `projects/` directory
- ❌ DO NOT modify any file under the `framework/` directory
- ✅ Page Objects, test data, and test cases must be created in their corresponding project directories
- ❌ DO NOT add new wrapper methods in framework

## 2. Page Object Conventions

### 2.1 Class Definition

```python
from playwright.sync_api import Page
from framework.base_page import BasePage
from framework.element_plus import ElementPlusMixin

class XxxPage(BasePage, ElementPlusMixin):
    path = "/xxx/path"
    menu_path = ["menu_1", "menu_2"]
```

### 2.2 data-testid Conventions

**IMPORTANT: Frontend projects must pre-embed data-testid attributes**

Before writing any test cases, you **MUST first use the `skills/add-data-testid` skill to pre-embed element test attributes into the frontend project under test**. This is a prerequisite for writing test cases.

**Using the skill:**
```
skills/add-data-testid
```

This skill automatically analyzes frontend code and adds `data-testid` attributes to key elements, ensuring test cases can be written based on stable test identifiers.

**Frontend elements MUST have data-testid attributes:**

```html
<input data-testid="login_input_username" />
<button data-testid="login_btn_submit">Sign in</button>
<div data-testid="dashboard_card_totalRevenue">
```

**Test cases MUST be written based on data-testid:**

```python
# Recommended: based on data-testid
page.fill_by_test_id("login_input_username", "admin")
page.click_by_test_id("login_btn_submit")

# Not recommended: using CSS or other selectors
page.locator("input[placeholder='Username']").fill("admin")
```

### 2.3 Method Naming

| Type | Naming | Example |
|-----|------|------|
| Action | `click_xxx()`, `fill_xxx()` | `click_add()`, `fill_product_form()` |
| Assertion | `should_xxx_visible()` | `should_table_contain_text()` |
| Getter | `get_xxx()` | `get_first_row_product_name()` |

### 2.4 Wrapper Example

```python
class ProductListPage(BasePage, ElementPlusMixin):
    path = "/product/list"

    def search(self, name: str):
        self.fill_by_test_id("product_list_search_input_name", name)
        self.click_by_test_id("product_list_search_btn_search")
        self.wait_for_table_loaded()

    def add_product(self, data: ProductData):
        self.click_add()
        self.fill_product_form(data)
        self.submit_form()

    def get_first_row_product_name(self) -> str:
        locator = self.page.locator(".el-table__body-wrapper tbody tr:first-child td:nth-child(2) .cell").first
        return locator.inner_text()
```

## 3. Test Case Writing Conventions

### 3.1 File Structure

```python
import pytest
import allure
from playwright.sync_api import Page

from projects.ecommerce.pages.xxx_page import XxxPage
from projects.ecommerce.data.xxx_data import XxxData

@allure.feature("Module Name")
@pytest.mark.xxx
class TestXxx:

    @allure.story("User Story")
    @allure.title("Test Title")
    def test_xxx(self, logged_page: Page):
        # Test code
```

### 3.2 Test Structure

```python
def test_xxx(self, logged_page: Page):
    page = XxxPage(logged_page)

    with allure.step("1. Action description | Expected: X | Actual: Y"):
        page.navigate()
        page.wait_for_table_loaded()

    with allure.step("2. Action description | Expected: X | Actual: Y"):
        page.perform_action()

    with allure.step("3. Assertion description | Expected: X | Actual: Y"):
        page.should_xxx_visible()
```

### 3.3 Test Example

```python
@allure.feature("Product Management")
@pytest.mark.product
class TestProductList:

    @allure.story("Product Search")
    @allure.title("Search product - by name")
    def test_search_product(self, logged_page: Page):
        page = ProductListPage(logged_page)

        with allure.step("1. Navigate to product list page | Expected: table loaded"):
            page.navigate()
            page.wait_for_table_loaded()

        with allure.step("2. Search for the first product in the list"):
            first_product_name = page.get_first_row_product_name()
            page.search(first_product_name)
            page.should_table_contain_text(first_product_name)
```

## 3. Generating Test Cases Based on data-testid (Guidelines)

### 3.1 data-testid Mapping Table

**Mapping table file structure** (`projects/xxx/data/elements_map.py`):

```python
# E-commerce project - page element mapping table
ELEMENTS_MAP = {
    "login_page": {
        "username_input": "login_input_username",
        "password_input": "login_input_password",
        "submit_btn": "login_btn_submit",
        "validation_msg": "login_form_validation_msg"
    },
    "dashboard_page": {
        "total_revenue_card": "dashboard_card_totalRevenue",
        "total_orders_card": "dashboard_card_totalOrders",
        "sales_trend_chart": "dashboard_chart_sales_trend",
        "order_status_chart": "dashboard_chart_order_status"
    },
    "product_list_page": {
        "search_input": "product_list_search_input_name",
        "search_btn": "product_list_search_btn_search",
        "add_btn": "product_list_toolbar_btn_add",
        "table_body": "product_list_table_body",
        "edit_btn_prefix": "product_list_table_btn_edit_",
        "delete_btn_prefix": "product_list_table_btn_delete_"
    }
}
```

### 3.2 Test Case Generation Workflow

**Step 1: Analyze the data-testid mapping table**

AI identifies interactive page elements based on `ELEMENTS_MAP`:

```python
# Identify login_page elements
login_elements = ELEMENTS_MAP["login_page"]
# → username_input, password_input, submit_btn, validation_msg
```

**Step 2: Identify test scenarios**

AI generates test scenarios based on element combinations:

| Element Combination | Test Scenario |
|---------|---------|
| `username_input + password_input + submit_btn` | User login success/failure |
| `search_input + search_btn` | Search functionality |
| `add_btn + form_fields + submit` | Create functionality |
| `edit_btn + form_fields` | Edit functionality |
| `delete_btn` | Delete functionality |

**Step 3: Generate test cases**

```python
# Example of AI-generated test case
@allure.feature("Login Module")
@pytest.mark.login
class TestLogin:

    @allure.story("Successful Login")
    @allure.title("Admin login succeeds")
    def test_login_success(self, page: Page):
        login_page = LoginPage(page)

        with allure.step("1. Enter username | data-testid: login_input_username"):
            login_page.fill_by_test_id("login_input_username", "admin")

        with allure.step("2. Enter password | data-testid: login_input_password"):
            login_page.fill_by_test_id("login_input_password", "admin123")

        with allure.step("3. Click login button | data-testid: login_btn_submit"):
            login_page.click_by_test_id("login_btn_submit")

        with allure.step("4. Verify navigation to welcome page | Expected: URL contains welcome"):
            login_page.should_navigate_to_welcome()
```

**Step 4: Validate test cases**

AI must verify based on `data-testid` that:
- ✅ All elements use the `get_by_test_id()` method
- ✅ Test steps include data-testid mapping
- ✅ Assertions use `to_be_visible()` + timeout

### 3.3 Test Case Template (AI Generated)

**Search functionality test template:**

```python
@allure.feature("Module Name")
@pytest.mark.xxx
class TestXxx:

    @allure.story("Search Functionality")
    @allure.title("Search by {field} - {search_value}")
    def test_search_by_{field}(self, logged_page: Page):
        page = XxxPage(logged_page)

        with allure.step("1. Navigate to page | data-testid: xxx"):
            page.navigate()
            page.wait_for_table_loaded()

        with allure.step(f"2. Enter search keyword | data-testid: search_input"):
            page.fill_by_test_id("{search_input_id}", "{search_value}")

        with allure.step(f"3. Click search button | data-testid: search_btn"):
            page.click_by_test_id("{search_btn_id}")
            page.wait_for_table_loaded()

        with allure.step(f"4. Verify search results | Expected: results contain {search_value}"):
            page.should_table_contain_text("{search_value}")
```

### 3.4 Test Case Construction Rules

**Required steps:**

1. **Navigation step**: `page.navigate()` + `wait_for_table_loaded()`
2. **Action step**: use `fill_by_test_id()`, `click_by_test_id()`
3. **Verification step**: use `expect()`, `should_xxx_visible()`

```python
# Correct example
with allure.step("1. Navigate to page | data-testid: menu_product"):
    page.navigate()
    page.wait_for_table_loaded()

with allure.step("2. Fill form | data-testid: form_input_name"):
    page.fill_by_test_id("form_input_name", "Test Product")

with allure.step("3. Click save | data-testid: form_btn_save"):
    page.click_by_test_id("form_btn_save")
    page.expect_success_message()
```

## 4. Test Data Management

### 4.1 Data Class Design

```python
from dataclasses import dataclass, field
from framework.data_factory import BaseData, fake

@dataclass
class ProductData:
    name: str = field(default_factory=lambda: f"test_product_{BaseData.random_str()}")
    sku: str = field(default_factory=BaseData.random_sku)
    price: str = "99.90"
    desc: str = field(default_factory=lambda: fake.sentence())

@dataclass
class ShippingData:
    shipping_no: str = field(default_factory=BaseData.random_tracking_no)
```

### 4.2 Data Factory

```python
class BaseData:
    @staticmethod
    def random_str(length: int = 8) -> str:
        return fake.uuid4()[:length]

    @staticmethod
    def random_sku() -> str:
        return f"SKU-{fake.bothify('????-####')}"

    @staticmethod
    def random_tracking_no() -> str:
        return f"SF{fake.numerify('############')}"
```

## 5. Fixture Management

### 5.1 Browser Context Management

```python
# projects/xxx/conftest.py

@pytest.fixture(scope="session")
def logged_context(browser: Browser) -> BrowserContext:
    """Authenticated context - session scoped"""
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://localhost:8848/#/login")
    page.get_by_test_id("login_input_username").fill("admin")
    page.get_by_test_id("login_input_password").fill("admin123")
    page.get_by_test_id("login_btn_submit").click()
    page.wait_for_url("**/welcome**")
    yield context
    context.close()

@pytest.fixture
def logged_page(logged_context: BrowserContext) -> Page:
    """Authenticated page - test scoped"""
    page = logged_context.new_page()
    page.goto("http://localhost:8848/#/welcome")
    yield page
    page.close()
```

## 6. ElementPlus Component Wrappers

```python
class ElementPlusMixin:
    def expect_success_message(self):
        expect(self.page.locator(".el-message--success").first).to_be_visible(timeout=5000)

    def expect_error_message(self):
        expect(self.page.locator(".el-message--error").first).to_be_visible(timeout=5000)

    def expect_dialog_visible(self):
        expect(self.page.locator(".el-dialog").first).to_be_visible(timeout=5000)

    def should_table_contain_text(self, text: str):
        expect(self.page.locator(".el-table__body-wrapper").locator(f"text={text}")).to_be_visible(timeout=5000)
```

## 7. Running Tests

```bash
# Run all tests
pytest projects/ecommerce/tests/ -v

# Run a specific module
pytest projects/ecommerce/tests/product/ -v -m product

# Generate Allure report
pytest --alluredir=reports/allure-results

# View report
allure serve reports/allure-results
```

## 8. Best Practices

### 8.1 Core Principles

**Write test cases based on data-testid:**

1. **Analyze element mapping table** → identify interactive elements
2. **Identify business scenarios** → combine elements into test scenarios
3. **Generate test cases** → include navigation, action, and verification steps
4. **Validate data mapping** → ensure every step uses data-testid

**Required steps:**

- Navigation step: `page.navigate()` + `wait_for_table_loaded()`
- Action step: `fill_by_test_id()`, `click_by_test_id()`
- Verification step: `expect()`, `should_xxx_visible()`

### ✅ Recommended Practices

- All elements use `data-testid` attributes
- Page Object methods are clearly named
- Use `allure.feature/story/title` markers
- Use `allure.step` to record test steps
- Use `@dataclass` to manage test data
- Use `logged_context` + `logged_page` fixtures
- Test steps include "Expected/Actual" descriptions
- Generate test cases based on the data-testid mapping table and business flows

### ❌ Anti-Patterns

- Locating elements with CSS selectors
- Hard-coding data in tests
- Sharing the same page instance across multiple tests
- Test steps without expected results
- Missing allure markers
- Writing test cases without data-testid
