import jwt
from jwt import ExpiredSignatureError, InvalidTokenError
from datetime import datetime
from typing import Dict

class AuthenticationError(Exception):
    """Custom exception for authentication errors."""
    pass

class JWTAuth:
    def __init__(self, secret_key: str):
        self.secret_key = secret_key

    def decode(self, token: str) -> Dict:
        """
        Decodes a JWT token and returns the payload if valid.
        
        Raises AuthenticationError for expired, invalid, or missing tokens.
        """
        if not token:
            raise AuthenticationError("Token is missing")

        try:
            # Decode the token with the provided secret key
            payload = jwt.decode(token, self.secret_key, algorithms=["HS256"])
            
            # Validate expiration manually in case of any discrepancies
            if payload.get('exp') and datetime.utcfromtimestamp(payload['exp']) < datetime.utcnow():
                raise AuthenticationError("Token has expired")
            
            return payload

        except ExpiredSignatureError:
            raise AuthenticationError("Token has expired")
        except InvalidTokenError:
            raise AuthenticationError("Invalid token")

# Usage example (not to be included in production/test files):
# jwt_auth = JWTAuth(secret_key="your_secret_key")
# try:
#     payload = jwt_auth.decode("your_jwt_token")
# except AuthenticationError as e:
#     print(str(e))