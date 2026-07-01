import pytest
import allure
from playwright.sync_api import Page

from projects.ecommerce.pages.dashboard_page import DashboardPage


@allure.feature("仪表盘")
@pytest.mark.dashboard
class TestDashboard:

    @allure.story("统计卡片")
    @allure.title("仪表盘统计卡片可见性检查")
    def test_dashboard_cards_visible(self, logged_page: Page):
        dashboard = DashboardPage(logged_page)
        with allure.step("1. 已在首页，验证总营收卡片可见 | 期望: 可见 | 实际: 元素存在且可见"):
            dashboard.should_card_visible("total_revenue")
        with allure.step("2. 验证订单总数卡片可见 | 期望: 可见 | 实际: 元素存在且可见"):
            dashboard.should_card_visible("total_orders")
        with allure.step("3. 验证客户总数卡片可见 | 期望: 可见 | 实际: 元素存在且可见"):
            dashboard.should_card_visible("total_customers")
        with allure.step("4. 验证商品总数卡片可见 | 期望: 可见 | 实际: 元素存在且可见"):
            dashboard.should_card_visible("total_products")

    @allure.story("图表")
    @allure.title("仪表盘图表可见性检查")
    def test_dashboard_charts_visible(self, logged_page: Page):
        dashboard = DashboardPage(logged_page)
        with allure.step("1. 已在首页，验证销售趋势折线图可见 | 期望: 可见 | 实际: 元素存在且可见"):
            dashboard.should_chart_visible("sales_trend")
        with allure.step("2. 验证订单状态分布饼图可见 | 期望: 可见 | 实际: 元素存在且可见"):
            dashboard.should_chart_visible("order_status")
        with allure.step("3. 验证分类销售占比环形图可见 | 期望: 可见 | 实际: 元素存在且可见"):
            dashboard.should_chart_visible("category_ratio")
