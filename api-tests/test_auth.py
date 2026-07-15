"""Smoke and authentication tests. Maps to TC-01, TC-02, TC-03."""

import pytest
import requests


@pytest.mark.smoke
def test_api_health_check(base_url):
    """TC-01: /ping should confirm the API is up."""
    resp = requests.get(f"{base_url}/ping", timeout=10)
    assert resp.status_code == 201


@pytest.mark.smoke
def test_create_token_with_valid_credentials(base_url):
    """TC-02: valid credentials return a token."""
    resp = requests.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=10,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert "token" in body
    assert len(body["token"]) > 0


@pytest.mark.negative
@pytest.mark.xfail(reason="BUG-002: API returns 200 with 'Bad credentials' body instead of 401")
def test_create_token_with_invalid_credentials_returns_401(base_url):
    """TC-03: invalid credentials should return 401 Unauthorized."""
    resp = requests.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "wrongpass"},
        timeout=10,
    )
    assert resp.status_code == 401


@pytest.mark.negative
def test_invalid_credentials_do_not_return_token(base_url):
    """TC-03 (workaround check): the body must not contain a token."""
    resp = requests.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "wrongpass"},
        timeout=10,
    )
    assert "token" not in resp.json()
    assert resp.json().get("reason") == "Bad credentials"
