from playwright.sync_api import Page

from framework.base_page import BasePage
from framework.element_plus import ElementPlusMixin
from projects.ecommerce.data.product_data import ProductData
from projects.ecommerce.config import MENU_ECOMMERCE, MENU_PRODUCT_LIST


class ProductListPage(BasePage, ElementPlusMixin):
    path = "/product/list"
    menu_path = [MENU_ECOMMERCE, MENU_PRODUCT_LIST]

    def __init__(self, page: Page):
        super().__init__(page)

    def search(self, name: str):
        self.fill_by_test_id("product_list_search_input_name", name)
        self.click_by_test_id("product_list_search_btn_search")
        self.wait_for_table_loaded()

    def reset_search(self):
        self.click_by_test_id("product_list_search_btn_reset")

    def click_add(self):
        self.click_by_test_id("product_list_toolbar_btn_add")
        self.expect_dialog_visible()

    def fill_product_form(self, data: ProductData):
        self.fill_by_test_id("product_list_dialog_input_name", data.name)
        self.fill_by_test_id("product_list_dialog_input_sku", data.sku)
        self.fill_number_by_test_id("product_list_dialog_input_price", data.price)
        self.fill_number_by_test_id("product_list_dialog_input_original_price", data.original_price)
        self.fill_number_by_test_id("product_list_dialog_input_stock", data.stock)
        self.fill_number_by_test_id("product_list_dialog_input_sort", data.sort)
        if data.desc:
            self.fill_by_test_id("product_list_dialog_textarea_desc", data.desc)

    def submit_form(self):
        self.click_by_test_id("product_list_dialog_btn_confirm")

    def cancel_form(self):
        self.click_by_test_id("product_list_dialog_btn_cancel")

    def add_product(self, data: ProductData):
        self.click_add()
        self.fill_product_form(data)
        self.submit_form()

    def edit_product(self, row_id: int):
        self.row_locator("product_list_table_btn_edit", row_id).click()
        self.expect_dialog_visible()

    def delete_product(self, row_id: int):
        self.row_locator("product_list_table_btn_delete", row_id).click()
        self.confirm_popover()

    def toggle_status(self, row_id: int):
        self.row_locator("product_list_table_switch_status", row_id).click()

    def get_first_row_status_switch(self):
        return self.first_row("product_list_table_switch_status_")

    def get_first_row_edit_btn(self):
        return self.first_row("product_list_table_btn_edit_")

    def get_first_row_delete_btn(self):
        return self.first_row("product_list_table_btn_delete_")

    def get_first_row_product_name(self) -> str:
        locator = self.page.locator(".el-table__body-wrapper tbody tr:first-child td:nth-child(2) .cell").first
        return locator.inner_text()
