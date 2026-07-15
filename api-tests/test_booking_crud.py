"""Booking CRUD lifecycle tests. Maps to TC-04..TC-07, TC-10..TC-14, TC-16, TC-18..TC-20."""

import pytest
import requests

from conftest import VALID_BOOKING

UPDATED_BOOKING = {
    "firstname": "Aiyana",
    "lastname": "Updated",
    "totalprice": 300,
    "depositpaid": False,
    "bookingdates": {"checkin": "2026-09-01", "checkout": "2026-09-10"},
    "additionalneeds": "Late checkout",
}


@pytest.mark.smoke
def test_get_all_booking_ids(base_url):
    """TC-04: listing returns an array of objects with bookingid."""
    resp = requests.get(f"{base_url}/booking", timeout=10)
    assert resp.status_code == 200
    body = resp.json()
    assert isinstance(body, list)
    if body:
        assert "bookingid" in body[0]


def test_create_booking_with_valid_payload(new_booking, base_url):
    """TC-07: created booking echoes the payload and returns an id."""
    booking_id, payload = new_booking
    assert isinstance(booking_id, int)

    resp = requests.get(f"{base_url}/booking/{booking_id}", timeout=10)
    assert resp.status_code == 200
    body = resp.json()
    assert body["firstname"] == payload["firstname"]
    assert body["lastname"] == payload["lastname"]
    assert body["totalprice"] == payload["totalprice"]
    assert body["depositpaid"] == payload["depositpaid"]
    assert body["bookingdates"] == payload["bookingdates"]


def test_get_booking_by_id_returns_full_schema(new_booking, base_url):
    """TC-05: booking object contains every expected field."""
    booking_id, _ = new_booking
    resp = requests.get(f"{base_url}/booking/{booking_id}", timeout=10)
    assert resp.status_code == 200
    body = resp.json()
    for field in ("firstname", "lastname", "totalprice", "depositpaid", "bookingdates"):
        assert field in body, f"Missing field: {field}"
    assert "checkin" in body["bookingdates"]
    assert "checkout" in body["bookingdates"]


def test_filter_bookings_by_firstname(new_booking, base_url):
    """TC-10: filtering by firstname returns the created booking."""
    booking_id, payload = new_booking
    resp = requests.get(
        f"{base_url}/booking",
        params={"firstname": payload["firstname"], "lastname": payload["lastname"]},
        timeout=10,
    )
    assert resp.status_code == 200
    ids = [item["bookingid"] for item in resp.json()]
    assert booking_id in ids


def test_full_update_with_valid_token(new_booking, base_url, auth_token):
    """TC-12: PUT replaces the whole booking."""
    booking_id, _ = new_booking
    resp = requests.put(
        f"{base_url}/booking/{booking_id}",
        json=UPDATED_BOOKING,
        headers={"Cookie": f"token={auth_token}"},
        timeout=10,
    )
    assert resp.status_code == 200
    assert resp.json()["lastname"] == "Updated"
    assert resp.json()["totalprice"] == 300


def test_partial_update_changes_only_target_field(new_booking, base_url, auth_token):
    """TC-14: PATCH updates one field and leaves the rest intact."""
    booking_id, payload = new_booking
    resp = requests.patch(
        f"{base_url}/booking/{booking_id}",
        json={"lastname": "Sharma"},
        headers={"Cookie": f"token={auth_token}"},
        timeout=10,
    )
    assert resp.status_code == 200
    body = resp.json()
    assert body["lastname"] == "Sharma"
    assert body["firstname"] == payload["firstname"]  # unchanged
    assert body["totalprice"] == payload["totalprice"]  # unchanged


def test_delete_booking_then_get_returns_404(base_url, auth_token):
    """TC-16 + TC-18: deleted booking is no longer retrievable."""
    create = requests.post(f"{base_url}/booking", json=VALID_BOOKING, timeout=10)
    booking_id = create.json()["bookingid"]

    delete = requests.delete(
        f"{base_url}/booking/{booking_id}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=10,
    )
    # Restful-Booker returns 201 on delete (documented quirk)
    assert delete.status_code == 201

    get_after = requests.get(f"{base_url}/booking/{booking_id}", timeout=10)
    assert get_after.status_code == 404


@pytest.mark.boundary
def test_create_one_night_stay(base_url, auth_token):
    """TC-19: boundary — checkout is exactly one day after checkin."""
    payload = dict(VALID_BOOKING)
    payload["bookingdates"] = {"checkin": "2026-08-01", "checkout": "2026-08-02"}
    resp = requests.post(f"{base_url}/booking", json=payload, timeout=10)
    assert resp.status_code == 200
    assert resp.json()["booking"]["bookingdates"] == payload["bookingdates"]
    # cleanup
    requests.delete(
        f"{base_url}/booking/{resp.json()['bookingid']}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=10,
    )


@pytest.mark.boundary
def test_create_booking_with_unicode_name(base_url, auth_token):
    """TC-20: names with non-ASCII characters are stored intact."""
    payload = dict(VALID_BOOKING)
    payload["firstname"] = "आयना"
    resp = requests.post(f"{base_url}/booking", json=payload, timeout=10)
    assert resp.status_code == 200
    assert resp.json()["booking"]["firstname"] == "आयना"
    requests.delete(
        f"{base_url}/booking/{resp.json()['bookingid']}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=10,
    )
