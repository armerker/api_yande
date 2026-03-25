import os

from dotenv import load_dotenv

load_dotenv()

Y_URL = os.getenv('Y_URL')
Y_BASE = os.getenv('Y_BASE')
Y_FULL_URL = Y_URL + Y_BASE
Y_PASSWORD = os.getenv('Y_PASSWORD')


