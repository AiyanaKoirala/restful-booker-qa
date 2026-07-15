"""Negative and error-handling tests. Maps to TC-06, TC-08, TC-13, TC-15, TC-17."""

import pytest
import requests

from conftest import VALID_BOOKING


@pytest.mark.negative
def test_get_nonexistent_booking_returns_404(base_url):
    """TC-06: unknown booking id returns 404."""
    resp = requests.get(f"{base_url}/booking/999999999", timeout=10)
    assert resp.status_code == 404


@pytest.mark.negative
@pytest.mark.xfail(reason="BUG-001: API returns 500 instead of 400 on missing required field")
def test_create_booking_missing_required_field_returns_400(base_url):
    """TC-08: missing firstname should be a client error (400), not 500."""
    payload = {k: v for k, v in VALID_BOOKING.items() if k != "firstname"}
    resp = requests.post(f"{base_url}/booking", json=payload, timeout=10)
    assert resp.status_code == 400


@pytest.mark.negative
def test_update_without_token_is_forbidden(new_booking, base_url):
    """TC-13: PUT with no auth returns 403."""
    booking_id, payload = new_booking
    resp = requests.put(f"{base_url}/booking/{booking_id}", json=payload, timeout=10)
    assert resp.status_code == 403


@pytest.mark.negative
def test_update_with_invalid_token_is_forbidden(new_booking, base_url):
    """TC-15: PATCH with a bogus token returns 403."""
    booking_id, _ = new_booking
    resp = requests.patch(
        f"{base_url}/booking/{booking_id}",
        json={"lastname": "Hacker"},
        headers={"Cookie": "token=abc123invalid"},
        timeout=10,
    )
    assert resp.status_code == 403


@pytest.mark.negative
def test_delete_without_token_is_forbidden(new_booking, base_url):
    """TC-17: DELETE with no auth returns 403 and booking still exists."""
    booking_id, _ = new_booking
    resp = requests.delete(f"{base_url}/booking/{booking_id}", timeout=10)
    assert resp.status_code == 403

    still_there = requests.get(f"{base_url}/booking/{booking_id}", timeout=10)
    assert still_there.status_code == 200
