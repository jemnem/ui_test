from playwright.sync_api import Page

from framework.base_page import BasePage
from framework.element_plus import ElementPlusMixin
from projects.ecommerce.data.product_data import ShippingData
from projects.ecommerce.config import MENU_ECOMMERCE, MENU_ORDER_LIST


class OrderListPage(BasePage, ElementPlusMixin):
    path = "/order/list"
    menu_path = [MENU_ECOMMERCE, MENU_ORDER_LIST]

    def __init__(self, page: Page):
        super().__init__(page)

    def search(self, order_no: str):
        self.fill_by_test_id("order_list_search_input_order_no", order_no)
        self.click_by_test_id("order_list_search_btn_search")
        self.wait_for_table_loaded()

    def reset_search(self):
        self.click_by_test_id("order_list_search_btn_reset")

    def switch_tab(self, tab_name: str):
        self.switch_el_tab(tab_name)

    def view_detail(self, row_id: int):
        self.row_locator("order_list_table_btn_detail", row_id).click()

    def close_detail_drawer(self):
        self.click_by_test_id("order_list_drawer_btn_close")

    def ship(self, row_id: int, shipping_data: ShippingData):
        self.row_locator("order_list_table_btn_ship", row_id).click()
        self.fill_by_test_id("order_list_drawer_input_shipping_no", shipping_data.shipping_no)
        self.click_by_test_id("order_list_ship_btn_confirm")

    def cancel_order(self, row_id: int):
        self.row_locator("order_list_table_btn_cancel", row_id).click()
        self.confirm_popover()

    def get_first_ship_btn(self):
        return self.first_row("order_list_table_btn_ship_")

    def get_first_cancel_btn(self):
        return self.first_row("order_list_table_btn_cancel_")

    def get_first_detail_btn(self):
        return self.first_row("order_list_table_btn_detail_")

    def get_drawer_info(self, field: str) -> str:
        return self.get_text_by_test_id(f"order_list_drawer_info_{field}")
