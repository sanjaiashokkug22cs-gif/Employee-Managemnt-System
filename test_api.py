import requests
import json

BASE_URL = "http://127.0.0.1:5000/api"

def test_login():
    print("Testing Login...")
    # Using the correct email from init_db.py: admin@em.com
    payload = {"email": "admin@em.com", "password": "123"}
    response = requests.post(f"{BASE_URL}/login", json=payload)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    assert response.status_code == 200
    assert response.json()["email"] == "admin@em.com"

def test_get_employees():
    print("\nTesting Get Employees...")
    response = requests.get(f"{BASE_URL}/employees")
    print(f"Status: {response.status_code}")
    employees = response.json()
    print(f"Count: {len(employees)}")
    assert response.status_code == 200
    assert len(employees) > 0

def test_submit_leave():
    print("\nTesting Submit Leave...")
    payload = {
        "userId": 2,
        "userName": "Sanjay",
        "userEmail": "sanjay@gmail.com",
        "reason": "Test Vacation",
        "leaveType": "Sick",
        "startDate": "2026-03-26",
        "endDate": "2026-03-27"
    }
    response = requests.post(f"{BASE_URL}/leaves", json=payload)
    print(f"Status: {response.status_code}")
    leave = response.json()
    print(f"Leave ID: {leave['_id']}")
    assert response.status_code == 201
    return leave['_id']

def test_update_leave(leave_id):
    print(f"\nTesting Update Leave Status for {leave_id}...")
    payload = {"status": "approved"}
    response = requests.patch(f"{BASE_URL}/leaves/{leave_id}", json=payload)
    print(f"Status: {response.status_code}")
    assert response.status_code == 200

if __name__ == "__main__":
    try:
        test_login()
        test_get_employees()
        lid = test_submit_leave()
        test_update_leave(lid)
        print("\nAll tests passed!")
    except Exception as e:
        print(f"\nTest failed: {e}")
