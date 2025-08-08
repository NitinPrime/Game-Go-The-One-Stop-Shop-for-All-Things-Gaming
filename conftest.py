# conftest.py

import pytest

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to use for tests (chrome or firefox)"
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in headless mode"
    )

@pytest.fixture
def browser(request):
    return request.config.getoption("--browser")

@pytest.fixture
def headless(request):
    return request.config.getoption("--headless")
