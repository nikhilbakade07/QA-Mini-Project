import pytest

@pytest.fixture(scope="function", autouse=True)
def set_up(page):
    page.set_viewport_size({"width": 1280, "height": 720})
    yield
    # Task 7: Screenshot on failure logic can be added here
