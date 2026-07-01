import pytest
import allure
from playwright.sync_api import Page

from projects.ecommerce.pages.product.product_list_page import ProductListPage
from projects.ecommerce.data.product_data import ProductData


@allure.feature("商品管理")
@pytest.mark.product
class TestProductList:

    @allure.story("商品搜索")
    @allure.title("搜索商品-按名称搜索")
    def test_search_product(self, logged_page: Page):
        page = ProductListPage(logged_page)
        with allure.step("1. 导航到商品列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 搜索商品列表中的第一项 | 期望: 表格包含该商品 | 实际: 匹配文本可见"):
            first_product_name = page.get_first_row_product_name()
            page.search(first_product_name)
            page.should_table_contain_text(first_product_name)

    @allure.story("商品新增")
    @allure.title("新增商品")
    def test_add_product(self, logged_page: Page):
        page = ProductListPage(logged_page)
        data = ProductData()
        with allure.step("1. 导航到商品列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step(f"2. 点击新增并填写表单(名称={data.name}) | 期望: 弹窗填写成功"):
            page.add_product(data)
        with allure.step("3. 确认提交 | 期望: 成功提示 | 实际: .el-message--success 可见"):
            page.expect_success_message()

    @allure.story("商品编辑")
    @allure.title("编辑商品-修改商品名称")
    def test_edit_product(self, logged_page: Page):
        page = ProductListPage(logged_page)
        with allure.step("1. 导航到商品列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 点击第一行编辑按钮 | 期望: 编辑弹窗出现 | 实际: .el-dialog 可见"):
            page.get_first_row_edit_btn().click()
            page.expect_dialog_visible()
        with allure.step("3. 修改名称为'编辑后商品名'并提交 | 期望: 成功提示 | 实际: .el-message--success 可见"):
            page.fill_by_test_id("product_list_dialog_input_name", "编辑后商品名")
            page.submit_form()
            page.expect_success_message()

    @allure.story("商品删除")
    @allure.title("删除商品-删除第一行商品")
    def test_delete_product(self, logged_page: Page):
        page = ProductListPage(logged_page)
        with allure.step("1. 导航到商品列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 点击删除并确认 | 期望: 成功提示 | 实际: .el-message--success 可见"):
            page.get_first_row_delete_btn().click()
            page.confirm_popover()
            page.expect_success_message()

    @allure.story("商品状态切换")
    @allure.title("切换商品上架/下架状态")
    def test_toggle_product_status(self, logged_page: Page):
        page = ProductListPage(logged_page)
        with allure.step("1. 导航到商品列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 点击第一行上架/下架开关 | 期望: 成功提示 | 实际: .el-message--success 可见"):
            page.get_first_row_status_switch().click()
            page.expect_success_message()
