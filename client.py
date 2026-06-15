import requests
from exceptions import CredError, urlError
import time
from typing import Union

class makeConnection:
    def __init__(self, api_key: str = None, baseurl: str = 'http://test.com/', inputurl: str = None, connectionTimeout: Union[int, float] = None, payload: dict = None):
        self.api_key = api_key
        self.baseurl = baseurl
        self.connectionTimeout = connectionTimeout
        self.inputurl = inputurl
        self.payload = payload or {}
        self.session = requests.Session()
        
    def request(self, url : str, method : str, data: dict):
        self._validateCred()
        self._validateUrl()
        self._setParams()
        
        
        if method == 'GET':
            response = (f"GET -> {self.baseurl}/{self.inputurl}/{self.payload}")
        elif method == 'POST':
            response = (f"POST -> {self.baseurl}/{self.inputurl}/{self.payload}")
            
        else:
            print('WRONG METHOD')
            return
        
        return response
        
    def _validateCred(self):
        if not self.api_key:
            raise CredError('Please enter a valid API KEY')
        
        
    def _validateUrl(self):
        if not self.inputurl:
            raise urlError('Pleasae enter a valid URL endpoint')
        
    def _setParams(self):
        self.payload.update({'timestamp': int(time.time()) * 1000})
        self.payload.update({'api_key': self.api_key})
    
    def get_coin(self, url, coin):
        if coin:
            self.payload.update({'coin': coin})
            
        return print(self.request(url=url, method='GET', data=self.payload))
        
        