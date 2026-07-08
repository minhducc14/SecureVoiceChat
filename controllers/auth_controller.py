from services.auth_service import AuthService
from user_session import UserSession


class AuthController:

    def _validate_input(self, username, password):
        """Hàm helper để kiểm tra input trống."""
        if not username or not username.strip():
            return False, "Username cannot be empty."
        if not password or not password.strip():
            return False, "Password cannot be empty."
        return True, None

    def login(self, username, password):
        is_valid, error_msg = self._validate_input(username, password)
        if not is_valid:
            return False, error_msg

        user = AuthService.login(username, password)
        if not user:
            return False, "Invalid username or password."

        UserSession.login(user["username"], user["id"])
        UserSession.public_key = user.get("public_key")

        return True, "Login successful."

    def register(self, username, password):
        is_valid, error_msg = self._validate_input(username, password)
        if not is_valid:
            return False, error_msg

        if AuthService.register(username, password):
            return True, "Registration successful."

        return False, "Username already exists."
