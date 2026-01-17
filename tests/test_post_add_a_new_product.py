import json
import requests
from jsonschema import validate
from utils import api_client

def test_add_new_product(common_headers):

    with open("test_data/add_a_new_product.json","r") as f:
        data = json.load(f)

    response = api_client.post("/products",headers=common_headers,payload=data)
    assert response.status_code == 201
    products = response.json()
    print(json.dumps(products, indent=4))
    print(response.status_code)

    with open("test_data/add_a_new_product.json","r") as file:
        schema = json.load(file)

    validate(instance=products,schema=schema)



# def test_add_new_product():
#     BASE_URL = "https://fakestoreapi.com"
#     ENDPOINT = "/products"
#
#     HEADERS = {
#         "Content-Type": "application/json"
#     }
#
#     payload = {
#         "id": 0,
#         "title": "string",
#         "price": 0.1,
#         "description": "string",
#         "category": "string",
#         "image": "https://example.com"
#     }
#
#     response = requests.post(BASE_URL + ENDPOINT, headers=HEADERS, json=payload)
#
#     assert response.status_code == 201
#
#     products = response.json()
#
#     print(json.dumps(products, indent=4))
#
#     print(response.status_code)
