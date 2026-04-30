import requests

URL = "http://smartstay-backend-12345.azurewebsites.net/api/v1/auth/login"

def test_auth():
    print("Testing Register:")
    res = requests.post(f"{URL}/register", json={
        "name": "Jane",
        "email": "jane@smartstay.com",
        "password": "testpassword",
        "role": "resident",
        "phoneNumber": "+123"
    })
    print(res.status_code, res.text)

    print("\nTesting Login:")
    res2 = requests.post(f"{URL}/login", json={
        "email": "jane@smartstay.com",
        "password": "testpassword"
    })
    print(res2.status_code, res2.text)

    if res2.status_code == 200:
        token = res2.json().get("access_token")
        print("\nTesting /me:")
        res3 = requests.get(f"{URL}/me", headers={"Authorization": f"Bearer {token}"})
        print(res3.status_code, res3.text)

if __name__ == "__main__":
    test_auth()
