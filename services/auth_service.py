from database.user_repository import (
    login_user,
    register_user,
    get_all_users
)
from crypto.rsa_crypto import generate_key_pair
from database.user_repository import get_username


class AuthService:

    @staticmethod
    def login(username, password):
        return login_user(username, password)

    @staticmethod
    def register(username, password):
        success = register_user(
            username,
            password
        )
        if success:
            generate_key_pair(username)
        return success

    @staticmethod
    def users():
        return get_all_users()

    @staticmethod
    def get_username(user_id):
        return get_username(user_id)
