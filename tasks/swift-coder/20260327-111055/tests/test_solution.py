import pytest
import jwt
from datetime import datetime, timedelta
from src.solution import JWTAuth, AuthenticationError

SECRET_KEY = 'test_secret_key'
jwt_auth = JWTAuth(secret_key=SECRET_KEY)

def generate_token(payload, secret_key=SECRET_KEY, exp_time=None):
    """Helper function to generate a JWT."""
    if exp_time:
        payload['exp'] = exp_time
    return jwt.encode(payload, secret_key, algorithm='HS256')

def test_jwt_decode_valid_token():
    payload = {'user_id': 123}
    token = generate_token(payload)
    decoded = jwt_auth.decode(token)
    assert decoded['user_id'] == 123

def test_jwt_decode_expired_token():
    payload = {'user_id': 123}
    expired_time = datetime.utcnow() - timedelta(seconds=1)
    token = generate_token(payload, exp_time=expired_time)
    
    with pytest.raises(AuthenticationError) as excinfo:
        jwt_auth.decode(token)

    assert 'expired' in str(excinfo.value)

def test_jwt_decode_invalid_token():
    invalid_token = "this.is.an.invalid.token"
    
    with pytest.raises(AuthenticationError) as excinfo:
        jwt_auth.decode(invalid_token)

    assert 'Invalid token' in str(excinfo.value)

def test_jwt_decode_missing_token():
    with pytest.raises(AuthenticationError) as excinfo:
        jwt_auth.decode('')

    assert 'missing' in str(excinfo.value)

def test_jwt_decode_tampered_token():
    payload = {'user_id': 123}
    token = generate_token(payload)
    tampered_token = token + 'tampered'
    
    with pytest.raises(AuthenticationError) as excinfo:
        jwt_auth.decode(tampered_token)

    assert 'Invalid token' in str(excinfo.value)