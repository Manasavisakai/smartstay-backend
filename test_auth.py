import requests

URL = "http://smartstay-backend-12345.azurewebsites.net/api/v1/auth/login"

def test_auth():
    print("Testing Register:")
    res = requests.post(f"{URL}/register", json={
        "name": "Jane",
        "email": "jane@smartstay.com",
        "password": "testpassword",
        "role": "resident"
    })
    print(res.status_code, res.text)
    
    print("\nTesting Login:")
    res2 = requests.post(f"{URL}/login", json={
        "email": "jane@smartstay.com",
        "password": "testpassword"
    })
    print(res2.status_code, res2.text)

if __name__ == "__main__":
    test_auth()
