from playwright.sync_api import Page, expect

from framework.base_page import BasePage


class DashboardPage(BasePage):
    path = "/welcome"
    menu_path = []

    CARDS = {
        "total_revenue": "dashboard_card_totalRevenue",
        "total_orders": "dashboard_card_totalOrders",
        "total_customers": "dashboard_card_totalCustomers",
        "total_products": "dashboard_card_totalProducts",
    }

    CHARTS = {
        "sales_trend": "dashboard_chart_sales_trend",
        "order_status": "dashboard_chart_order_status",
        "category_ratio": "dashboard_chart_category_ratio",
    }

    TABLES = {
        "hot_products": "dashboard_table_hot_products",
        "latest_orders": "dashboard_table_latest_orders",
    }

    def __init__(self, page: Page):
        super().__init__(page)

    def should_card_visible(self, card_name: str):
        test_id = self.CARDS[card_name]
        expect(self.locator_by_test_id(test_id)).to_be_visible(timeout=10000)

    def should_chart_visible(self, chart_name: str):
        test_id = self.CHARTS[chart_name]
        expect(self.locator_by_test_id(test_id)).to_be_visible(timeout=10000)

    def should_table_visible(self, table_name: str):
        test_id = self.TABLES[table_name]
        expect(self.locator_by_test_id(test_id)).to_be_visible(timeout=10000)

    def get_card_value(self, card_name: str) -> str:
        test_id = self.CARDS[card_name]
        return self.locator_by_test_id(test_id).inner_text()
