# Test Plan — Restful-Booker API

**Version:** 1.0
**Prepared by:** Aiyana Koirala
**Date:** July 2026

## 1. Objective
Validate the functional correctness, reliability, and error handling of the
Restful-Booker hotel booking API across all CRUD operations and authentication.

## 2. Scope

### In scope
- Authentication (`/auth`)
- Booking lifecycle: create, read, update (full & partial), delete
- Filtering bookings by name and date
- Negative scenarios: invalid input, missing fields, unauthorized access
- Response status codes, response bodies, and schema correctness

### Out of scope
- Performance / load testing
- Security penetration testing
- UI testing (API-only system)

## 3. Test approach
| Level | Approach |
|---|---|
| Smoke | Automated (pytest) — API health & core endpoints |
| Functional | Manual test cases + automated regression suite |
| Negative | Automated boundary and error-handling checks |

## 4. Entry criteria
- API is reachable at `https://restful-booker.herokuapp.com`
- Test environment (Python 3.10+, pytest, requests) installed

## 5. Exit criteria
- 100% of planned test cases executed
- All critical/high defects reported and documented
- Automated suite passes or failures are triaged as known defects

## 6. Deliverables
- Test cases (`test-cases.md`)
- Automated test suite (`api-tests/`)
- Bug reports (`bug-reports.md`)
- Test execution report (pytest HTML report)

## 7. Risks
- Restful-Booker is a shared public sandbox: data resets periodically and
  other users' data may appear in list responses. Tests are designed to be
  independent and create their own test data.
