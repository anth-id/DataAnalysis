from abc import ABC, abstractmethod
import requests
from typing import Any


class BaseApi(ABC):
    def __init__(self, url:str, params:dict):
        self.url = url
        self.params = params

    @abstractmethod
    def getresults(self) -> list[Any]:
        '''
        Abstract method to show that every child class needs this method.
        '''
        pass
        

    def getrequest(self) -> Any :
        '''
        Creating a function to call api and save to a python readable JSON file. 
        Since this is a general function to call the API. We set the return type annotation to Any.
        Error handling for different API responses
        '''
        try:
                
            response = requests.get(self.url, self.params, timeout=10)
            response.raise_for_status()

        except requests.exceptions.ConnectionError:
            print ("Connection failed. Check your internet or the URL")

        except requests.exceptions.Timeout:
            print("Request timed out. The server is too slow")

        except requests.exceptions.HTTPError as e:
            status_code:int = e.response.status_code if e.response is not None else 0 

            if status_code == 401:
                print("Unathorized. Check your API key ")

            elif status_code == 404:
                print(f"Not found. Check endpoint URL on {self.url}")

            elif status_code == 429:
                print("Rate limited. Slow down your requests")

            elif status_code == 500:
                print("Server error. Try again later")
            
            else:
                print(f"HTTP error {status_code} from {self.url}")

        try:
            return response.json()

        except ValueError:
                raise ConnectionError (f"The api didnt return JSON from: {self.url}")

