import requests

url = "http://127.0.0.1:8000/workflows"

# CREATE
create = requests.post(url, json={"id": 1, "name": "Onboarding", "description": "Process d'arrivée d'un nouvel employé"})
print("CREATE:", create.status_code, create.json())

# READ ALL
read_all = requests.get(url)
print("READ ALL:", read_all.status_code, read_all.json())

# READ ONE
read_one = requests.get(f"{url}/1")
print("READ ONE:", read_one.status_code, read_one.json())

# UPDATE
update = requests.put(f"{url}/1", json={"id": 1, "name": "Onboarding v2", "description": "Mise à jour du workflow", "active": True})
print("UPDATE:", update.status_code, update.json())

# DELETE
delete = requests.delete(f"{url}/1")
print("DELETE:", delete.status_code, delete.json())

# READ ALL after DELETE
read_after = requests.get(url)
print("READ ALL after DELETE:", read_after.status_code, read_after.json())
