import json
import time
import allure
import pytest
from jsonschema import validate, ValidationError
from utils import api_client


# =========================================================
# POSITIVE TESTS
# =========================================================

@allure.feature("Products API")
@allure.story("Get all products - success")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_products(common_headers):
    response = api_client.get("/products", headers=common_headers)
    assert response.status_code == 200

    products = response.json()
    assert isinstance(products, list)
    assert len(products) > 0

    allure.attach(
        json.dumps(products, indent=4),
        name="Products API Response",
        attachment_type=allure.attachment_type.JSON
    )

    with open("schemas/product_schema.json") as f:
        schema = json.load(f)

    try:
        validate(instance=products[0], schema=schema)
    except ValidationError as e:
        assert False, f"Schema validation failed: {e.message}"


@allure.feature("Products API")
@allure.story("Get all products - response time SLA")
@allure.severity(allure.severity_level.CRITICAL)
def test_get_all_products_response_time(common_headers):
    start_time = time.time()
    response = api_client.get("/products", headers=common_headers)
    end_time = time.time()

    response_time = end_time - start_time

    allure.attach(
        f"Response Time: {response_time:.2f} seconds",
        name="Response Time SLA"
    )

    assert response.status_code == 200
    assert response_time <= 3   # Buffered SLA for public API


# =========================================================
# NEGATIVE / BEHAVIOR TESTS
# =========================================================

@allure.feature("Products API")
@allure.story("Invalid endpoint returns 404")
@allure.severity(allure.severity_level.NORMAL)
def test_get_all_products_invalid_endpoint(common_headers):
    response = api_client.get("/productss", headers=common_headers)
    assert response.status_code == 404


@allure.feature("Products API")
@allure.story("POST method behavior on products endpoint")
@allure.severity(allure.severity_level.MINOR)
def test_post_products_behavior(common_headers):
    """
    FakeStore allows POST on /products and returns 201.
    """
    response = api_client.post("/products", headers=common_headers)
    assert response.status_code == 201


@allure.feature("Products API")
@allure.story("Invalid path handling behavior")
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.parametrize(
    "endpoint",
    [
        "/products/",
        "/products//",
        "/products/abc"
    ]
)
def test_products_invalid_path_behavior(common_headers, endpoint):
    """
    FakeStore returns 200 for these paths.
    Response body may or may not be JSON.
    """
    response = api_client.get(endpoint, headers=common_headers)
    assert response.status_code == 200

    # Safely validate body only if JSON is present
    content_type = response.headers.get("Content-Type", "")
    if "application/json" in content_type:
        data = response.json()
        assert isinstance(data, list)








# def test_get_all_products():
#     response = requests.get(f"{BASE_URL}/products")
#
#     # response MUST remain Response object
#     assert response.status_code == 200
#
#     # Extract JSON safely
#     products = response.json()
#
#     # Beautified output (DO NOT overwrite response)
#     response_data = json.dumps(products, indent=4)
#     print(response_data)
#     # Validations
#     assert isinstance(products, list)
#     assert len(products) > 0
#
#     print(json.dumps(products[0]["rating"],indent=4))
#
#     with open("test_data/product_schema.json","r") as f:
#         schema = json.load(f)
#
#     validate(instance=products[0], schema= schema)






