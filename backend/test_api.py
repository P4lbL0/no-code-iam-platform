import requests

BASE_URL = "http://127.0.0.1:8000/identities"

# 1. CREATE
new_identity = {"id": 1, "name": "Alice", "email": "alice@example.com"}
r = requests.post(BASE_URL + "/", json=new_identity)
print("CREATE:", r.status_code, r.json())

# 2. READ ALL
r = requests.get(BASE_URL + "/")
print("READ ALL:", r.status_code, r.json())

# 3. READ ONE
r = requests.get(BASE_URL + "/1")
print("READ ONE:", r.status_code, r.json())

# 4. UPDATE
updated_identity = {"id": 1, "name": "Alice Updated", "email": "alice@update.com"}
r = requests.put(BASE_URL + "/1", json=updated_identity)
print("UPDATE:", r.status_code, r.json())

# 5. DELETE
r = requests.delete(BASE_URL + "/1")
print("DELETE:", r.status_code, r.json())

# 6. READ ALL après suppression
r = requests.get(BASE_URL + "/")
print("READ ALL after DELETE:", r.status_code, r.json())
