# Bug Reports

## Bug Report Template

| Field | Description |
|---|---|
| Bug ID | Unique identifier (BUG-XXX) |
| Title | One-line summary: what is wrong, where |
| Severity | Critical / Major / Minor / Trivial |
| Priority | High / Medium / Low |
| Environment | API base URL, client used, date |
| Steps to Reproduce | Numbered, exact steps anyone can follow |
| Expected Result | What should happen per requirements/HTTP standards |
| Actual Result | What actually happens |
| Evidence | Response body / screenshot |
| Related Test Case | TC ID from test-cases.md |

---

## BUG-001 — Missing required field returns 500 instead of 400

- **Severity:** Major | **Priority:** High
- **Environment:** https://restful-booker.herokuapp.com, Postman, July 2026
- **Related test case:** TC-08

**Steps to reproduce**
1. Send `POST /booking` with `Content-Type: application/json`
2. Use a valid payload but **omit the `firstname` field**

**Expected result**
`400 Bad Request` with a validation message identifying the missing field.
Client errors must never surface as server errors (HTTP semantics, RFC 9110).

**Actual result**
`500 Internal Server Error` — the server crashes on the missing field instead
of validating input.

**Impact**
Consumers cannot distinguish their own invalid requests from genuine server
outages; monitoring/alerting would produce false positives.

---

## BUG-002 — Invalid credentials return 200 OK instead of 401

- **Severity:** Major | **Priority:** High
- **Environment:** https://restful-booker.herokuapp.com, Postman, July 2026
- **Related test case:** TC-03

**Steps to reproduce**
1. Send `POST /auth` with body `{ "username": "admin", "password": "wrongpass" }`

**Expected result**
`401 Unauthorized`.

**Actual result**
`200 OK` with body `{ "reason": "Bad credentials" }`.

**Impact**
Clients checking only the status code will treat a failed login as success,
leading to broken auth flows downstream.
