
import json
from jsonschema import validate
from utils import api_client

def test_get_a_single_product(common_headers):
    product_id = 1
    response = api_client.get(f"/products/{product_id}",headers=common_headers)
    assert response.status_code == 200

    products = response.json()
    print(json.dumps(products, indent=4))

    assert isinstance(products, dict)

    with open("schemas/product_schema.json") as f:
        product_schema = json.load(f)

    validate(instance=products, schema=product_schema)

# def test_get_a_single_product():
#     product_id = 1
#     response = requests.get(f"{BASE_URL}/products/{product_id}")
#
#     # Status code validation
#     assert response.status_code == 200
#
#     # Parse response body
#     product = response.json()
#
#     # Type validation
#     assert isinstance(product, dict)
#
#     # Print beautified single product
#     print(json.dumps(product, indent=4))
#
#     # Load schema
#     with open("test_data/product_schema.json") as f:
#         product_schema = json.load(f)
#
#     # Schema validation
#     validate(instance=product, schema=product_schema)
