from database.key_repository import (
    private_key_path,
    public_key_path
)


class KeyService:

    @staticmethod
    def private_key(username):

        return private_key_path(username)

    @staticmethod
    def public_key(username):

        return public_key_path(username)
