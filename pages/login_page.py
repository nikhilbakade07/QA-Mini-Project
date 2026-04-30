class LoginPage:
    def __init__(self, page):
        self.page = page
        self._username = page.locator("[data-test='username']")
        self._password = page.locator("[data-test='password']")
        self._login_btn = page.locator("[data-test='login-button']")
        self._error_msg = page.locator("[data-test='error']")

    def navigate(self):
        self.page.goto("/")

    def login(self, user, pwd):
        self._username.fill(user)
        self._password.fill(pwd)
        self._login_btn.click()

    def get_error_text(self):
        return self._error_msg.inner_text()
