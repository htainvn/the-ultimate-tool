from py_singleton import singleton
import requests
from typing import Dict

@singleton
class NEOAgent:
    def __init__(self, cookie: str):
        self.cookie = cookie
        self.base_url = "https://neo.example.com/api"
    
    def find_events(self, service: str, commit: str, event_type: str):
        pass