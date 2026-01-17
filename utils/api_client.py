import requests
from requests.adapters import HTTPAdapter
from urllib3 import Retry
from config.config import BASE_URL,TIMEOUT

session = requests.Session()

retry_strategy = Retry(
    total = 3,
    status_forcelist= [500, 502, 503, 504],
    allowed_methods= ['GET', 'POST','PUT','DELETE'],
    backoff_factor= 2,
    raise_on_status= False

)

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount('https://', adapter)
session.mount('https://', adapter)

def get(endpoint,headers=None,params=None):
    return session.get(
        url = BASE_URL + endpoint,
        headers = headers,
        params = params,
        timeout = TIMEOUT
    )
def post(endpoint, headers=None, payload=None):
    return session.post(
        url=BASE_URL + endpoint,
        headers=headers,
        json=payload,
        timeout=TIMEOUT
    )


def put(endpoint, headers=None, payload=None):
    return session.put(
        url=BASE_URL + endpoint,
        headers=headers,
        json=payload,
        timeout=TIMEOUT
    )


def delete(endpoint, headers=None):
    return session.delete(
        url=BASE_URL + endpoint,
        headers=headers,
        timeout=TIMEOUT
    )

# def get(endpoint,headers=None,params=None):
#     return requests.get(BASE_URL + endpoint,headers = headers, params = params)
#
# def post(endpoint,headers=None,payload=None):
#     return requests.post(BASE_URL + endpoint, headers = headers, JSON = payload)
#
# def put(endpoint,headers=None,payload=None):
#     return requests.put(BASE_URL + endpoint, headers = headers, JSON = payload)
#
# def patch(endpoint,headers=None,payload=None):
#     return requests.patch(BASE_URL + endpoint, headers = headers, JSON = payload)
#
# def delete(endpoint,headers=None,payload=None):
#     return requests.delete(BASE_URL + endpoint, headers = headers, JSON = payload)



