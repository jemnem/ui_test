# Playwright UI 自动化测试指南

## 一、项目架构

```
ui_automation_test/
├── framework/              # 核心框架层（不可修改）
│   ├── base_page.py       # 基础页面类
│   ├── element_plus.py    # Element Plus 封装
│   ├── data_factory.py    # 数据工厂
│   ├── config.py          # 配置
│   ├── conftest.py        # 核心 fixture
│   └── report.py          # 报告工具
├── projects/              # 项目层（所有测试代码在此编写）
│   └── ecommerce/         # 电商项目
│       ├── pages/         # Page Object 层
│       ├── data/          # 测试数据层
│       ├── tests/         # 测试用例层
│       └── conftest.py    # 项目 fixture
└── reports/               # 测试报告
```

**重要原则：**
- ✅ 所有测试代码必须在 `projects/` 目录下编写
- ❌ 禁止修改 `framework/` 目录下的任何文件
- ✅ Page Object、测试数据、测试用例都在对应项目目录下创建
- ❌ 不要在 framework 中添加新的封装方法

## 二、Page Object 封装规范

### 2.1 类定义

```python
from playwright.sync_api import Page
from framework.base_page import BasePage
from framework.element_plus import ElementPlusMixin

class XxxPage(BasePage, ElementPlusMixin):
    path = "/xxx/path"
    menu_path = ["menu_1", "menu_2"]
```

### 2.2 data-testid 规范

**重要：前端项目必须预埋 data-testid 属性**

在开始编写测试用例之前，**必须先使用 `skills/add-data-testid` 技能为待测试的前端项目预埋元素测试属性**。这是测试用例编写的前提条件。

**使用技能：**
```
skills/add-data-testid
```

该技能会自动分析前端代码并为关键元素添加 `data-testid` 属性，确保测试用例可以基于稳定的测试标识符编写。

**前端元素必须有 data-testid 属性：**

```html
<input data-testid="login_input_username" />
<button data-testid="login_btn_submit">登录</button>
<div data-testid="dashboard_card_totalRevenue">
```

**测试用例必须基于 data-testid 编写：**

```python
# 推荐：基于 data-testid
page.fill_by_test_id("login_input_username", "admin")
page.click_by_test_id("login_btn_submit")

# 不推荐：使用 CSS 等选择器
page.locator("input[placeholder='用户名']").fill("admin")
```

### 2.3 方法命名

| 类型 | 命名 | 示例 |
|-----|------|------|
| 操作 | `click_xxx()`, `fill_xxx()` | `click_add()`, `fill_product_form()` |
| 断言 | `should_xxx_visible()` | `should_table_contain_text()` |
| 获取 | `get_xxx()` | `get_first_row_product_name()` |

### 2.4 封装示例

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

## 三、测试用例编写规范

### 3.1 文件结构

```python
import pytest
import allure
from playwright.sync_api import Page

from projects.ecommerce.pages.xxx_page import XxxPage
from projects.ecommerce.data.xxx_data import XxxData

@allure.feature("模块名称")
@pytest.mark.xxx
class TestXxx:
    
    @allure.story("用户故事")
    @allure.title("测试标题")
    def test_xxx(self, logged_page: Page):
        # 测试代码
```

### 3.2 测试结构

```python
def test_xxx(self, logged_page: Page):
    page = XxxPage(logged_page)
    
    with allure.step("1. 操作描述 | 期望: X | 实际: Y"):
        page.navigate()
        page.wait_for_table_loaded()
    
    with allure.step("2. 操作描述 | 期望: X | 实际: Y"):
        page.perform_action()
    
    with allure.step("3. 断言描述 | 期望: X | 实际: Y"):
        page.should_xxx_visible()
```

### 3.3 测试示例

```python
@allure.feature("商品管理")
@pytest.mark.product
class TestProductList:

    @allure.story("商品搜索")
    @allure.title("搜索商品-按名称搜索")
    def test_search_product(self, logged_page: Page):
        page = ProductListPage(logged_page)
        
        with allure.step("1. 导航到商品列表页 | 期望: 表格加载完成"):
            page.navigate()
            page.wait_for_table_loaded()
        
        with allure.step("2. 搜索商品列表中的第一项"):
            first_product_name = page.get_first_row_product_name()
            page.search(first_product_name)
            page.should_table_contain_text(first_product_name)
```

## 三、基于 data-testid 生成测试用例（指导规范）

### 3.1 data-testid 映射表

**映射表文件结构**（`projects/xxx/data/elements_map.py`）：

```python
# 电商项目 - 页面元素映射表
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

### 3.2 生成测试用例流程

**步骤 1：分析 data-testid 映射表**

AI 根据 `ELEMENTS_MAP` 识别页面可操作元素：

```python
# 识login_page 元素
login_elements = ELEMENTS_MAP["login_page"]
# → username_input, password_input, submit_btn, validation_msg
```

**步骤 2：识别测试场景**

AI 基于元素组合生成测试场景：

| 元素组合 | 测试场景 |
|---------|---------|
| `username_input + password_input + submit_btn` | 用户登录成功/失败 |
| `search_input + search_btn` | 搜索功能 |
| `add_btn + form_fields + submit` | 新增功能 |
| `edit_btn + form_fields` | 编辑功能 |
| `delete_btn` | 删除功能 |

**步骤 3：生成测试用例**

```python
# AI 自动生成的测试用例示例
@allure.feature("登录模块")
@pytest.mark.login
class TestLogin:

    @allure.story("成功登录")
    @allure.title("管理员登录成功")
    def test_login_success(self, page: Page):
        login_page = LoginPage(page)
        
        with allure.step("1. 输入用户名 | data-testid: login_input_username"):
            login_page.fill_by_test_id("login_input_username", "admin")
        
        with allure.step("2. 输入密码 | data-testid: login_input_password"):
            login_page.fill_by_test_id("login_input_password", "admin123")
        
        with allure.step("3. 点击登录按钮 | data-testid: login_btn_submit"):
            login_page.click_by_test_id("login_btn_submit")
        
        with allure.step("4. 验证跳转欢迎页 | 期望: URL包含welcome"):
            login_page.should_navigate_to_welcome()
```

**步骤 4：验证测试用例**

AI 根据 `data-testid` 确保：
- ✅ 所有元素都使用 `get_by_test_id()` 方法
- ✅ 测试步骤包含 data-testid 映射
- ✅ 断言使用 `to_be_visible()` + timeout

### 3.3 测试用例模板（AI 生成）

**搜索功能测试模板：**

```python
@allure.feature("模块名称")
@pytest.mark.xxx
class TestXxx:

    @allure.story("搜索功能")
    @allure.title("按{字段}搜索-{搜索值}")
    def test_search_by_{field}(self, logged_page: Page):
        page = XxxPage(logged_page)
        
        with allure.step("1. 导航到页面 | data-testid: xxx"):
            page.navigate()
            page.wait_for_table_loaded()
        
        with allure.step(f"2. 输入搜索关键词 | data-testid: search_input"):
            page.fill_by_test_id("{search_input_id}", "{search_value}")
        
        with allure.step(f"3. 点击搜索按钮 | data-testid: search_btn"):
            page.click_by_test_id("{search_btn_id}")
            page.wait_for_table_loaded()
        
        with allure.step(f"4. 验证搜索结果 | 期望: 结果包含{search_value}"):
            page.should_table_contain_text("{search_value}")
```

### 3.4 测试用例构建规范

**必须包含的步骤：**

1. **导航步骤**：`page.navigate()` + `wait_for_table_loaded()`
2. **操作步骤**：使用 `fill_by_test_id()`, `click_by_test_id()`
3. **验证步骤**：使用 `expect()`, `should_xxx_visible()`

```python
# 正确示例
with allure.step("1. 导航到页面 | data-testid: menu_product"):
    page.navigate()
    page.wait_for_table_loaded()

with allure.step("2. 填写表单 | data-testid: form_input_name"):
    page.fill_by_test_id("form_input_name", "测试商品")

with allure.step("3. 点击保存 | data-testid: form_btn_save"):
    page.click_by_test_id("form_btn_save")
    page.expect_success_message()
```

## 四、测试数据管理

### 4.1 数据类设计

```python
from dataclasses import dataclass, field
from framework.data_factory import BaseData, fake

@dataclass
class ProductData:
    name: str = field(default_factory=lambda: f"测试商品_{BaseData.random_str()}")
    sku: str = field(default_factory=BaseData.random_sku)
    price: str = "99.90"
    desc: str = field(default_factory=lambda: fake.sentence())

@dataclass
class ShippingData:
    shipping_no: str = field(default_factory=BaseData.random_tracking_no)
```

### 4.2 数据工厂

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

## 五、Fixture 管理

### 5.1 浏览器上下文管理

```python
# projects/xxx/conftest.py

@pytest.fixture(scope="session")
def logged_context(browser: Browser) -> BrowserContext:
    """登录态上下文 - session 级别"""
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
    """登录后的页面 - 测试级别"""
    page = logged_context.new_page()
    page.goto("http://localhost:8848/#/welcome")
    yield page
    page.close()
```

## 六、ElementPlus 组件封装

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

## 七、运行命令

```bash
# 运行所有测试
pytest projects/ecommerce/tests/ -v

# 运行特定模块
pytest projects/ecommerce/tests/product/ -v -m product

# 生成 allure 报告
pytest --alluredir=reports/allure-results

# 查看报告
allure serve reports/allure-results
```

## 八、最佳实践

### 8.1 核心原则

**基于 data-testid 编写测试用例：**

1. **分析元素映射表** → 识别可操作元素
2. **识别业务场景** → 组合元素生成测试场景
3. **生成测试用例** → 包含导航、操作、验证步骤
4. **验证数据映射** → 确保所有步骤都使用 data-testid

**必须包含的步骤：**

- 导航步骤：`page.navigate()` + `wait_for_table_loaded()`
- 操作步骤：`fill_by_test_id()`, `click_by_test_id()`
- 验证步骤：`expect()`, `should_xxx_visible()`

### ✅ 推荐做法

- 所有元素使用 `data-testid` 属性
- Page Object 方法命名清晰
- 使用 `allure.feature/story/title` 标记
- 使用 `allure.step` 记录测试步骤
- 使用 `@dataclass` 管理测试数据
- 使用 `logged_context` + `logged_page` fixture
- 测试步骤包含"期望/实际"描述
- 基于 data-testid 映射表和业务流程生成测试用例

### ❌ 避免做法

- 使用 CSS 选择器定位元素
- 在测试中硬编码数据
- 多个测试共享同一个 page 实例
- 测试步骤不记录期望结果
- 不使用 allure 标记
- 不基于 data-testid 编写测试用例
