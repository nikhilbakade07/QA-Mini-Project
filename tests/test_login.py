import pytest
from pages.login_page import LoginPage


@pytest.mark.parametrize("user,pwd,expected", [
    ("standard_user", "secret_sauce", "success"),
    ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
    ("wrong_user", "wrong_pass", "Epic sadface: Username and password do not match")
])
def test_login_scenarios(page, user, pwd, expected):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login(user, pwd)

    if expected == "success":
        assert "/inventory.html" in page.url
    else:
        assert expected in login_page.get_error_text()
