from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_to_cart(page):
    login_page = LoginPage(page)
    inv_page = InventoryPage(page)

    login_page.navigate()
    login_page.login("standard_user", "secret_sauce")

    inv_page.add_to_cart(0)
    assert inv_page.get_cart_count() == "1"
