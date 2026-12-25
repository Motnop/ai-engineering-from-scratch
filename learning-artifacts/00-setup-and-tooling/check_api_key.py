import os

api_key = os.getenv("API_KEY")
if api_key:
    print("API key is set.")
else:
    print("API key is not set.")
