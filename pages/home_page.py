from pages.base_page import BasePage

class HomePage(BasePage):
    PAGE_TITLE = ".title"
    INVENTORY_CONTAINER = ".inventory_list"
    INVENTORY_ITEMS = ".inventory_item"

    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def is_logged_in(self) -> bool:
        return self.is_visible(self.INVENTORY_CONTAINER)

    def get_product_count(self) -> int:
        return len(self.page.query_selector_all(self.INVENTORY_ITEMS))