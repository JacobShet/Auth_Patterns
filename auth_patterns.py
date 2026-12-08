import requests

response = requests.get("https://api.github.com/user")
print(f"{response.status_code} {response.reason}")      # Recieves 401 Unauthorized from the server

response = requests.get("https://api.github.com/users/octocat")
print(f"{response.status_code} {response.reason}")      # Recieves 200 OK from the server


# Using a fake API key for testing and demonstration purposes.
# In the real world API keys should be stored in a .env variable.
api_key = "123abc456def"
def create_auth_headers(api_key, auth_type):
    if auth_type == "bearer":
        return {"Authorization": f"Bearer {api_key}"}
    elif auth_type == "api-key":
        return{f"X-API-Key": f"{api_key}"}