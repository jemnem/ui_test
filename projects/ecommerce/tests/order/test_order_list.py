import pytest
import allure
from playwright.sync_api import Page

from projects.ecommerce.pages.order.order_list_page import OrderListPage
from projects.ecommerce.data.product_data import ShippingData


@allure.feature("订单管理")
@pytest.mark.order
class TestOrderList:

    @allure.story("订单标签切换")
    @allure.title("切换订单状态标签页")
    def test_switch_tabs(self, logged_page: Page):
        page = OrderListPage(logged_page)
        with allure.step("1. 导航到订单列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 切换到'已付款'标签 | 期望: 已付款订单展示"):
            page.switch_tab("已付款")
        with allure.step("3. 切换到'已发货'标签 | 期望: 已发货订单展示"):
            page.switch_tab("已发货")
        with allure.step("4. 切换回'全部'标签 | 期望: 全部订单展示"):
            page.switch_tab("全部")

    @allure.story("订单详情")
    @allure.title("查看订单详情-打开和关闭抽屉")
    def test_view_order_detail(self, logged_page: Page):
        page = OrderListPage(logged_page)
        with allure.step("1. 导航到订单列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 点击第一行详情按钮 | 期望: 抽屉出现 | 实际: .el-drawer 可见"):
            page.get_first_detail_btn().click()
            page.should_drawer_visible()
        with allure.step("3. 关闭抽屉 | 期望: 抽屉关闭 | 实际: .el-drawer 不可见"):
            page.close_detail_drawer()
            page.should_drawer_hidden()

    @allure.story("订单发货")
    @allure.title("订单发货流程")
    def test_ship_order(self, logged_page: Page):
        page = OrderListPage(logged_page)
        with allure.step("1. 导航到订单列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 切换到'已付款'标签并查找发货按钮"):
            page.switch_tab("已付款")
            ship_btn = page.get_first_ship_btn()
        if ship_btn.is_visible():
            with allure.step("3. 点击发货并填写物流单号 | 期望: 发货弹窗出现"):
                shipping = ShippingData()
                ship_btn.click()
                page.fill_by_test_id("order_list_drawer_input_shipping_no", shipping.shipping_no)
            with allure.step("4. 确认发货 | 期望: 成功提示 | 实际: .el-message--success 可见"):
                page.click_by_test_id("order_list_ship_btn_confirm")
                page.expect_success_message()

    @allure.story("订单搜索")
    @allure.title("搜索订单-按订单号搜索")
    def test_search_order(self, logged_page: Page):
        page = OrderListPage(logged_page)
        with allure.step("1. 导航到订单列表页 | 期望: 表格加载完成 | 实际: 页面可见"):
            page.navigate()
            page.wait_for_table_loaded()
        with allure.step("2. 输入搜索关键词'ORD'并搜索 | 期望: 包含ORD的订单展示"):
            page.search("ORD")
