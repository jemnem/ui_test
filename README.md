# Playwright UI Automation Test Framework

[简体中文](README.zh-CN.md) | English

A Playwright-based UI automation test framework with a layered architecture (framework / page objects / test data / test cases), built for Python + pytest + Allure, and tailored for Element Plus admin applications.

## Features

- **Layered design**: `framework/` (core, read-only) and `projects/` (all test code)
- **data-testid driven**: stable element locators instead of brittle CSS selectors
- **Element Plus support**: ready-made wrappers for messages, dialogs, tables
- **Test data factory**: `@dataclass` + Faker for dynamic test data
- **Session-scoped login**: shared authenticated browser context via `logged_context` / `logged_page` fixtures
- **Allure reporting**: step-level reporting with Expected/Actual descriptions

## Project Structure

```
ui_test/
├── framework/              # Core framework layer (DO NOT modify)
│   ├── base_page.py        # Base page class
│   ├── element_plus.py     # Element Plus wrapper
│   ├── data_factory.py     # Data factory
│   ├── config.py           # Configuration
│   ├── conftest.py         # Core fixtures
│   └── report.py           # Reporting utilities
├── projects/               # Project layer (all test code goes here)
│   └── ecommerce/          # E-commerce project
│       ├── pages/          # Page Object layer
│       ├── data/           # Test data layer
│       ├── tests/          # Test case layer
│       └── conftest.py     # Project fixtures
├── skills/                 # AI skills (e.g. add-data-testid)
├── reports/                # Test reports
├── AGENTS.md               # AI agent coding guide (English)
└── README.md               # This file
```

## Quick Start

### Prerequisites

- Python 3.10+
- Node.js application under test running (e.g. `http://localhost:8848`)
- Allure CLI (for viewing reports)

### Installation

```bash
# Install dependencies
pip install -e .
# or: pip install pytest playwright allure-pytest faker

# Install Playwright browsers
playwright install chromium
```

### Run Tests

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

## Writing Tests

Key rules (see [AGENTS.md](AGENTS.md) for the full guide):

1. **All test code lives under `projects/`** — never modify `framework/`.
2. **Pre-embed `data-testid`** in the frontend first, using the `skills/add-data-testid` skill.
3. **Locate elements via `data-testid`**: `fill_by_test_id()`, `click_by_test_id()` — avoid CSS selectors.
4. **Test structure**: navigate → act → verify, wrapped in `allure.step` with Expected/Actual descriptions.
5. **Manage test data with `@dataclass`** + the data factory, never hard-code data in tests.

```python
@allure.feature("Product Management")
@pytest.mark.product
class TestProductList:

    @allure.story("Product Search")
    @allure.title("Search product - by name")
    def test_search_product(self, logged_page: Page):
        page = ProductListPage(logged_page)

        with allure.step("1. Navigate to product list | Expected: table loaded"):
            page.navigate()
            page.wait_for_table_loaded()

        with allure.step("2. Search for the first product"):
            name = page.get_first_row_product_name()
            page.search(name)
            page.should_table_contain_text(name)
```

## Documentation

- [AGENTS.md](AGENTS.md) — full coding conventions for AI agents and developers
- [README.zh-CN.md](README.zh-CN.md) — Chinese version of this document
