import requests
from logger import logger

class VSCodeConnector:
    def __init__(self, server_url):
        self.server_url = server_url

    def connect(self):
        try:
            response = requests.get(self.server_url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Connection error: {e}")
            return None
        
    def get(self, endpoint):
        try:
            response = requests.get(f"{self.server_url}/{endpoint}")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"GET request error: {e}")
            return None
        
    def post(self, endpoint, data):
        try:
            response = requests.post(f"{self.server_url}/{endpoint}", json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"POST request error: {e}")
            return None
        
    def start_debugging(self, program_path):
        data = {"program_path": program_path}
        return self.post("start_debugging", data)

    def get_variables(self, frame_id=None):
        if frame_id is None:
            return self.get("get_variables")
        return self.get(f"variables/{frame_id}")
    
    def evaluate_expression(self, expression, frame_id=None):
        data = {"expression": expression}
        if frame_id is not None:
            data["frame_id"] = frame_id
        return self.post("evaluate", data)