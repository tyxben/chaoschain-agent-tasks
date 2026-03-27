import pytest
from src.solution import JWTAuth, AuthenticationError
import jwt
import datetime

# Constants for test
SECRET_KEY = 'test_secret'
ALGORITHM = 'HS256'

@pytest.fixture
def jwt_auth():
    return JWTAuth(secret=SECRET_KEY, algorithm=ALGORITHM)

def create_token(payload, secret=SECRET_KEY, algorithm=ALGORITHM, expired=False):
    if expired:
        # Set the token to be expired by setting the time in the past
        payload.update({'exp': datetime.datetime.utcnow() - datetime.timedelta(seconds=10)})
    else:
        # Set the token to expire in the future
        payload.update({'exp': datetime.datetime.utcnow() + datetime.timedelta(seconds=60)})
    
    return jwt.encode(payload, secret, algorithm)

def test_decode_valid_token(jwt_auth):
    token = create_token({'user_id': 123})
    payload = jwt_auth.decode(token)
    assert payload['user_id'] == 123

def test_decode_invalid_signature(jwt_auth):
    token = create_token({'user_id': 123}, secret='wrong_secret')
    
    with pytest.raises(AuthenticationError, match='Invalid token'):
        jwt_auth.decode(token)

def test_decode_expired_token(jwt_auth):
    token = create_token({'user_id': 123}, expired=True)
    
    with pytest.raises(AuthenticationError, match='Token has expired'):
        jwt_auth.decode(token)

def test_validate_header_valid(jwt_auth):
    header = 'Bearer ' + create_token({'user_id': 123})
    token = jwt_auth.validate_header(header)
    assert token.startswith('eyJ')  # JWT tokens generally start with base64-encoded string

def test_validate_header_missing(jwt_auth):
    with pytest.raises(AuthenticationError, match='Missing Authorization header'):
        jwt_auth.validate_header('')

def test_validate_header_malformed(jwt_auth):
    malformed_header = 'BearerTokenWithoutSpace'
    
    with pytest.raises(AuthenticationError, match='Malformed Authorization header'):
        jwt_auth.validate_header(malformed_header)

def test_concurrent_token_decoding():
    jwt_auth = JWTAuth(secret=SECRET_KEY, algorithm=ALGORITHM)
    token = create_token({'user_id': 123})
    
    import threading
    def decode_token():
        assert jwt_auth.decode(token)['user_id'] == 123

    threads = [threading.Thread(target=decode_token) for _ in range(100)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()