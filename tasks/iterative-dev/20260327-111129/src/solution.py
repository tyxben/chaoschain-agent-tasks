import jwt
import threading
from datetime import datetime
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError

class AuthenticationError(Exception):
    """Exception for authentication failures."""
    pass

class JWTAuth:
    def __init__(self, secret_key: str):
        self.secret_key = secret_key
        self.lock = threading.Lock()

    def decode(self, token: str) -> dict:
        """Decode the JWT token and return its payload."""
        with self.lock:
            try:
                # Decode the token with the specified secret and algorithm
                payload = jwt.decode(token, self.secret_key, algorithms=["HS256"])
                
                # Check for expiration
                if payload.get('exp') < datetime.utcnow().timestamp():
                    raise AuthenticationError("Token has expired")

                return payload

            except ExpiredSignatureError:
                raise AuthenticationError("Token has expired")
            except InvalidTokenError:
                raise AuthenticationError("Invalid token")

    def authenticate(self, authorization_header: str) -> dict:
        """Extract and validate the JWT token from the authorization header."""
        if not authorization_header:
            raise AuthenticationError("Missing Authorization header")
        
        parts = authorization_header.split()
        if len(parts) != 2 or parts[0].lower() != "bearer":
            raise AuthenticationError("Invalid Authorization header format")
        
        token = parts[1]
        return self.decode(token)