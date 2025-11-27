from abc import ABC, staticmethod
import subprocess
import requests
import schedule
import time

class Helper(ABC):

    @staticmethod
    def createDialog(title: str, message: str):
        """Create a dialog box with the given title and message."""
        subprocess.run(['osacript', '-e', f'display dialog "{message}" with title "{title}"'])
    
    @staticmethod
    def getNeoCookie() -> str:
        """Send a request to a page and retrieve a cookie from the response."""
        neo_url = "https://example.com/neo"
        response = requests.get(neo_url)
        if 'Set-Cookie' in response.headers:
            cookie = response.headers['Set-Cookie']
            return cookie
        raise ValueError("Cookie not found in response headers")
    
    @staticmethod
    def doEveryDayAt(hour: int, minute: int, func: callable):
        """Schedule a function to run every day at a specific time."""
        schedule_time = f"{hour:02d}:{minute:02d}"
        schedule.every().day.at(schedule_time).do(func)
        
        while True:
            schedule.run_pending()
            time.sleep(1)