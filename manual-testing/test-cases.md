# Manual Test Cases — Restful-Booker API

**Tool used for execution:** Postman
**Legend:** P = Pass, F = Fail (see bug-reports.md)

| TC ID | Title | Precondition | Steps | Test Data | Expected Result | Status |
|---|---|---|---|---|---|---|
| TC-01 | Health check | API reachable | GET `/ping` | — | 201 Created | P |
| TC-02 | Create auth token — valid credentials | — | POST `/auth` with valid username/password | `admin` / `password123` | 200 OK, body contains `token` | P |
| TC-03 | Create auth token — invalid credentials | — | POST `/auth` with wrong password | `admin` / `wrongpass` | 401 Unauthorized | **F — BUG-002** |
| TC-04 | Get all booking IDs | ≥1 booking exists | GET `/booking` | — | 200 OK, JSON array of `{bookingid}` | P |
| TC-05 | Get booking by valid ID | Booking exists | GET `/booking/{id}` | valid id | 200 OK, full booking object | P |
| TC-06 | Get booking by non-existent ID | — | GET `/booking/999999` | 999999 | 404 Not Found | P |
| TC-07 | Create booking — all valid fields | — | POST `/booking` with full payload | see payload A | 200 OK, returns `bookingid` + echoed booking | P |
| TC-08 | Create booking — missing required field | — | POST `/booking` without `firstname` | payload A minus firstname | 400 Bad Request | **F — BUG-001** |
| TC-09 | Create booking — checkout before checkin | — | POST `/booking` with checkout < checkin | checkin 2026-08-10, checkout 2026-08-01 | 400 Bad Request or validation error | F (accepted — logged) |
| TC-10 | Filter bookings by firstname | Booking with known name exists | GET `/booking?firstname=X` | firstname=Aiyana | 200 OK, only matching IDs | P |
| TC-11 | Filter bookings by checkin date | Booking exists | GET `/booking?checkin=2026-08-01` | date | 200 OK, filtered list | P |
| TC-12 | Full update (PUT) with valid token | Booking + token exist | PUT `/booking/{id}` with Cookie: token | payload B | 200 OK, booking updated | P |
| TC-13 | Full update (PUT) without token | Booking exists | PUT `/booking/{id}` no auth | payload B | 403 Forbidden | P |
| TC-14 | Partial update (PATCH) single field | Booking + token exist | PATCH `/booking/{id}` `{ "lastname": "Sharma" }` | lastname only | 200 OK, only lastname changed | P |
| TC-15 | Partial update with invalid token | Booking exists | PATCH with Cookie: token=abc123 | bad token | 403 Forbidden | P |
| TC-16 | Delete booking with valid token | Booking + token exist | DELETE `/booking/{id}` with token | — | 201 Created (API quirk; documented) | P |
| TC-17 | Delete booking without token | Booking exists | DELETE `/booking/{id}` no auth | — | 403 Forbidden | P |
| TC-18 | Get deleted booking | Booking deleted in TC-16 | GET `/booking/{id}` | deleted id | 404 Not Found | P |
| TC-19 | Create booking — boundary: 1-night stay | — | POST `/booking` checkin = checkout − 1 day | 2026-08-01 → 2026-08-02 | 200 OK, dates stored correctly | P |
| TC-20 | Create booking — special characters in name | — | POST `/booking` firstname with unicode | `आयना` | 200 OK, name stored & returned intact | P |

## Test data payloads

**Payload A — valid booking**
```json
{
  "firstname": "Aiyana",
  "lastname": "Koirala",
  "totalprice": 250,
  "depositpaid": true,
  "bookingdates": { "checkin": "2026-08-01", "checkout": "2026-08-05" },
  "additionalneeds": "Breakfast"
}
```

**Payload B — updated booking**
```json
{
  "firstname": "Aiyana",
  "lastname": "Updated",
  "totalprice": 300,
  "depositpaid": false,
  "bookingdates": { "checkin": "2026-09-01", "checkout": "2026-09-10" },
  "additionalneeds": "Late checkout"
}
```
