class InventoryPage:
    def __init__(self, page):
        self.page = page
        self._header = page.locator(".title")
        self._items = page.locator(".inventory_item")
        self._cart_badge = page.locator(".shopping_cart_badge")

    def add_to_cart(self, index=0):
        self._items.nth(index).locator("button").click()

    def get_cart_count(self):
        return self._cart_badge.inner_text() if self._cart_badge.is_visible() else "0"
