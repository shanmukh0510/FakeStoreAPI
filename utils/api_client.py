import requests
from config.config import BASE_URL

def get(endpoint,headers=None,params=None):
    return requests.get(BASE_URL + endpoint,headers = headers, params = params)

def post(endpoint,headers=None,payload=None):
    return requests.post(BASE_URL + endpoint, headers = headers, json = payload)

def put(endpoint,headers=None,payload=None):
    return requests.put(BASE_URL + endpoint, headers = headers, json = payload)

def patch(endpoint,headers=None,payload=None):
    return requests.patch(BASE_URL + endpoint, headers = headers, json = payload)

def delete(endpoint,headers=None,payload=None):
    return requests.delete(BASE_URL + endpoint, headers = headers, json = payload)



