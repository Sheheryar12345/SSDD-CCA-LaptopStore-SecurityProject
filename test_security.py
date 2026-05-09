import pytest

# ---------------------------------------------------
# CHANGE THIS IMPORT WHEN TESTING
# ---------------------------------------------------

#  FOR VULNERABLE TESTING:
# from vulnerableapp import app

# 🟢 FOR SECURE TESTING:
from vulnerableapp import app


# ---------------------------------------------------
# TEST CLIENT
# ---------------------------------------------------
@pytest.fixture
def client():
    app.config['TESTING'] = True

    with app.test_client() as client:
        yield client


# ---------------------------------------------------
# TEST 1 → SQL INJECTION SHOULD BE BLOCKED
# ---------------------------------------------------
def test_sql_injection_blocked(client):

    response = client.post('/login', data={
        'username': "admin' --",
        'password': 'anything'
    })

    # Secure app should reject injection
    assert b'Login Failed' in response.data


# ---------------------------------------------------
# TEST 2 → XSS SHOULD BE SANITIZED
# ---------------------------------------------------
def test_xss_sanitized(client):

    payload = "<script>alert('XSS')</script>"

    response = client.post('/reviews', data={
        'content': payload
    })

    # Secure app should NOT return raw script
    assert payload.encode() not in response.data


# ---------------------------------------------------
# TEST 3 → IDOR SHOULD BE BLOCKED
# ---------------------------------------------------
def test_idor_blocked(client):

    # Login as user1
    client.post('/login', data={
        'username': 'user1',
        'password': 'pass1'
    })

    # Attempt to access another user's account
    response = client.get('/user?id=1')

    # Secure app should deny access
    assert b'Access Denied' in response.data