import os
from dotenv import load_dotenv

# Load environment variables from .env file located in the resources folder
load_dotenv(dotenv_path='resource/.env')

# Base URL of the website to test
URL = os.getenv("URL", "https://cert.hmhco.com/ui/login/") 

# Credentials for login
USERNAME = os.getenv("USERNAME", "your_username")
PASSWORD = os.getenv("PASSWORD", "your_password") 

# Excel report file path
REPORT_FOLDER = "reports"
REPORT_FILENAME = "AltTextReport.xlsx"

# Additional configuration constants
WAIT_TIME = 10  # Seconds to wait for elements
