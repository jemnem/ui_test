# Playwright UI 自动化测试框架

简体中文 | [English](README.md)

基于 Playwright 的 UI 自动化测试框架，采用分层架构（框架层 / Page Object 层 / 测试数据层 / 测试用例层），技术栈为 Python + pytest + Allure，面向 Element Plus 后台管理类应用设计。

## 特性

- **分层设计**：`framework/`（核心框架，只读）与 `projects/`（所有测试代码）
- **data-testid 驱动**：基于稳定的测试标识符定位元素，避免脆弱的 CSS 选择器
- **Element Plus 支持**：内置消息、弹窗、表格等组件封装
- **测试数据工厂**：`@dataclass` + Faker 动态生成测试数据
- **登录态复用**：通过 `logged_context` / `logged_page` fixture 提供 session 级登录态
- **Allure 报告**：步骤级报告，包含"期望/实际"描述

## 项目结构

```
ui_test/
├── framework/              # 核心框架层（不可修改）
│   ├── base_page.py        # 基础页面类
│   ├── element_plus.py     # Element Plus 封装
│   ├── data_factory.py     # 数据工厂
│   ├── config.py           # 配置
│   ├── conftest.py         # 核心 fixture
│   └── report.py           # 报告工具
├── projects/               # 项目层（所有测试代码在此编写）
│   └── ecommerce/          # 电商项目
│       ├── pages/          # Page Object 层
│       ├── data/           # 测试数据层
│       ├── tests/          # 测试用例层
│       └── conftest.py     # 项目 fixture
├── skills/                 # AI 技能（如 add-data-testid）
├── reports/                # 测试报告
├── AGENTS.md               # AI 编码指南（英文）
└── README.zh-CN.md         # 本文件
```

## 快速开始

### 环境要求

- Python 3.10+
- 被测前端应用已启动（如 `http://localhost:8848`）
- Allure CLI（用于查看报告）

### 安装依赖

```bash
# 安装依赖
pip install -e .
# 或：pip install pytest playwright allure-pytest faker

# 安装 Playwright 浏览器
playwright install chromium
```

### 运行测试

```bash
# 运行所有测试
pytest projects/ecommerce/tests/ -v

# 运行特定模块
pytest projects/ecommerce/tests/product/ -v -m product

# 生成 Allure 报告
pytest --alluredir=reports/allure-results

# 查看报告
allure serve reports/allure-results
```

## 编写测试

核心规则（完整指南见 [AGENTS.md](AGENTS.md)）：

1. **所有测试代码写在 `projects/` 下** —— 禁止修改 `framework/`。
2. **先预埋 `data-testid`**：使用 `skills/add-data-testid` 技能为前端项目预埋测试属性。
3. **基于 data-testid 定位元素**：`fill_by_test_id()`、`click_by_test_id()` —— 避免使用 CSS 选择器。
4. **测试结构**：导航 → 操作 → 验证，使用 `allure.step` 记录"期望/实际"描述。
5. **使用 `@dataclass` + 数据工厂管理测试数据**，禁止在测试中硬编码数据。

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
            name = page.get_first_row_product_name()
            page.search(name)
            page.should_table_contain_text(name)
```

## 文档

- [AGENTS.md](AGENTS.md) — 面向 AI Agent 和开发者的完整编码规范
- [README.md](README.md) — 本文档的英文版本
