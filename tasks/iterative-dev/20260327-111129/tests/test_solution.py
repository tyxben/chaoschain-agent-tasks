import unittest
from src.solution import JWTAuth, AuthenticationError
import jwt
from datetime import datetime, timedelta

class TestJWTAuth(unittest.TestCase):
    def setUp(self):
        self.secret_key = "test_secret"
        self.auth = JWTAuth(self.secret_key)

    def test_valid_token(self):
        # Create a valid token
        payload = {"user_id": 123, "exp": datetime.utcnow() + timedelta(hours=1)}
        token = jwt.encode(payload, self.secret_key, algorithm="HS256")
        auth_header = f"Bearer {token}"

        # Test decoding
        decoded_payload = self.auth.authenticate(auth_header)
        self.assertEqual(decoded_payload["user_id"], 123)

    def test_expired_token(self):
        # Create an expired token
        payload = {"user_id": 123, "exp": datetime.utcnow() - timedelta(hours=1)}
        token = jwt.encode(payload, self.secret_key, algorithm="HS256")
        auth_header = f"Bearer {token}"

        # Test decoding with expired token
        with self.assertRaises(AuthenticationError):
            self.auth.authenticate(auth_header)

    def test_invalid_token(self):
        # Create an invalid token
        auth_header = "Bearer invalid.token"

        # Test decoding with an invalid token
        with self.assertRaises(AuthenticationError):
            self.auth.authenticate(auth_header)

    def test_missing_token(self):
        # Missing Authorization header
        with self.assertRaises(AuthenticationError):
            self.auth.authenticate("")

    def test_wrong_scheme(self):
        # Wrong scheme in Authorization header
        auth_header = "Basic some_random_token"
        with self.assertRaises(AuthenticationError):
            self.auth.authenticate(auth_header)

if __name__ == "__main__":
    unittest.main()