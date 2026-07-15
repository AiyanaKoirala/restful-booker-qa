"""Shared fixtures for the Restful-Booker API test suite."""

import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"

VALID_BOOKING = {
    "firstname": "Aiyana",
    "lastname": "Koirala",
    "totalprice": 250,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-08-01", "checkout": "2026-08-05"},
    "additionalneeds": "Breakfast",
}


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def auth_token(base_url):
    """Create an auth token once per test session."""
    resp = requests.post(
        f"{base_url}/auth",
        json={"username": "admin", "password": "password123"},
        timeout=10,
    )
    assert resp.status_code == 200, "Auth endpoint unreachable"
    token = resp.json().get("token")
    assert token, "No token returned"
    return token


@pytest.fixture()
def new_booking(base_url):
    """Create a fresh booking for a test and yield (booking_id, payload)."""
    resp = requests.post(f"{base_url}/booking", json=VALID_BOOKING, timeout=10)
    assert resp.status_code == 200, f"Setup failed: {resp.status_code}"
    booking_id = resp.json()["bookingid"]
    yield booking_id, VALID_BOOKING
    # Teardown: best-effort delete so the sandbox stays clean
    try:
        token_resp = requests.post(
            f"{base_url}/auth",
            json={"username": "admin", "password": "password123"},
            timeout=10,
        )
        token = token_resp.json().get("token", "")
        requests.delete(
            f"{base_url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
            timeout=10,
        )
    except requests.RequestException:
        pass
