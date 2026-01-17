import pytest


@pytest.fixture(scope="session")
def common_headers():
    return {
        "Content-Type": "application/json"
    }

