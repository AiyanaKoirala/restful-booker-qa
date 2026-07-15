# Restful-Booker QA Project 🧪

End-to-end QA project covering **manual test design** and **automated API testing** for
[Restful-Booker](https://restful-booker.herokuapp.com) — a public hotel-booking REST API
built for testing practice.

**Author:** Aiyana Koirala · [LinkedIn](https://www.linkedin.com/in/aiyana-k-782a0716b/) · [GitHub](https://github.com/AiyanaKoirala)

---

## What this project demonstrates

| Skill | Where |
|---|---|
| Test planning | `manual-testing/test-plan.md` |
| Manual test case design | `manual-testing/test-cases.md` (20 test cases) |
| Bug reporting | `manual-testing/bug-report-template.md` + 2 real bugs found |
| API test automation (pytest + requests) | `api-tests/` (25+ automated checks) |
| Positive, negative & boundary testing | `api-tests/test_negative_cases.py` |
| Fixtures & test data management | `api-tests/conftest.py` |

## System under test

Restful-Booker exposes CRUD endpoints for hotel bookings:

- `POST /auth` — create auth token
- `GET /booking` — list booking IDs (filterable)
- `GET /booking/{id}` — get a booking
- `POST /booking` — create a booking
- `PUT /booking/{id}` / `PATCH /booking/{id}` — update (token required)
- `DELETE /booking/{id}` — delete (token required)

## Running the automated tests

```bash
# 1. Clone and enter the project
git clone https://github.com/AiyanaKoirala/restful-booker-qa.git
cd restful-booker-qa

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the full suite
pytest -v

# Run only smoke tests
pytest -v -m smoke

# Run only negative tests
pytest -v -m negative

# Generate an HTML report
pytest --html=report.html --self-contained-html
```

## Test strategy

1. **Smoke tests** verify the API is up and core endpoints respond.
2. **CRUD tests** cover the full booking lifecycle: create → read → update → delete.
3. **Negative tests** cover invalid credentials, missing fields, bad IDs, and
   unauthorized modification attempts.
4. Each automated test maps to a manual test case ID (TC-XX) for traceability.

## Bugs found during testing

See `manual-testing/bug-reports.md`. Notable findings:

- **BUG-001** — API returns `500 Internal Server Error` instead of `400 Bad Request`
  when required fields are missing on booking creation.
- **BUG-002** — Invalid auth credentials return `200 OK` with a "Bad credentials"
  body instead of `401 Unauthorized`.

*(These are known intentional quirks of Restful-Booker — documenting them demonstrates
real defect analysis.)*

## Tech stack

Python 3 · pytest · requests · pytest-html
