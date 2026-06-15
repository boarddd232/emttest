from urllib.parse import urlencode
from typing import Dict
import time
import hashlib
import hmac
from client import makeConnection


# TAB DEAL -----
L = 'x'
P = 'D'
API_KEY : str = 'YuEgbs72bWKJJ5JXA7P8WhQiq8CP7vMCFehdCc3WUjvHgN3iuiPFJBLKmyJZvTIt'
API_SECRET : str = 'b1xQL1jnmi6Fc7SSU6a5HvJCmH75OrhJycNIibiuTafOkZt7UtqBMbJJjY43EfgH'
TIMESTAMP = int(time.time())


params = {
    'Test':'Test'
}
cl = makeConnection(api_key=API_KEY, inputurl='LOLO/', payload=params)

cl.get_coin(url='XD', coin='BTC')





























