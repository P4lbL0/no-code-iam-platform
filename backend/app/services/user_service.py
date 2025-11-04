from typing import List, Optional
from app.models.user import User

# stockage en mémoire pour l'exemple
users_db: List[User] = []
current_id = 1

def get_all_users():
    return users_db

def get_user_by_id(user_id: int) -> Optional[User]:
    for user in users_db:
        if user.id == user_id:
            return user
    return None

def create_user(name: str, email: str) -> User:
    global current_id
    user = User(id=current_id, name=name, email=email)
    users_db.append(user)
    current_id += 1
    return user

def update_user(user_id: int, name: str, email: str) -> Optional[User]:
    user = get_user_by_id(user_id)
    if user:
        user.name = name
        user.email = email
    return user

def delete_user(user_id: int) -> bool:
    global users_db
    user = get_user_by_id(user_id)
    if user:
        users_db = [u for u in users_db if u.id != user_id]
        return True
    return False

