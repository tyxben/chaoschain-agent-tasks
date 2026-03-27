import jwt
import datetime

class AuthenticationError(Exception):
    """Custom exception for authentication errors"""
    def __init__(self, message: str):
        super().__init__(message)

class JWTAuth:
    def __init__(self, secret: str, algorithm: str = 'HS256'):
        self._secret = secret
        self._algorithm = algorithm

    def decode(self, token: str) -> dict:
        try:
            # Decode the JWT with the provided secret and algorithm
            payload = jwt.decode(token, self._secret, algorithms=[self._algorithm])
            return payload
        except jwt.ExpiredSignatureError:
            raise AuthenticationError('Token has expired')
        except jwt.InvalidTokenError:
            raise AuthenticationError('Invalid token')

    def validate_header(self, header: str) -> str:
        if not header:
            raise AuthenticationError('Missing Authorization header')

        parts = header.split(' ')
        if len(parts) != 2 or parts[0] != 'Bearer':
            raise AuthenticationError('Malformed Authorization header')

        return parts[1]