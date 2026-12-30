# web-application-security-lab
# Web Application Security Lab

**Name:** Kaniya J | **Register Number:** 312825205051

This is a practice website with deliberate weak points, run only on my own laptop. `app_before.py` is unsafe code for learning. Do not put it online.

## OWASP Analysis (2025)
| Finding | OWASP category |
|---|---|
| Changing the profile ID showed another user's data | A01 Broken Access Control |
| Login bypass using SQL Injection | A05 Injection |
| Script ran from the search box (XSS) | A05 Injection |

## Vulnerability Report
| Vulnerability | Test | Impact | Severity | Proof |
|---|---|---|---|---|
| Broken Access Control | `/profile?id=2` | Private note exposed | High | step3-access-control |
| SQL Injection | `admin' --` | Login without password | Critical | step4-sqli |
| Reflected XSS | `<script>alert('XSS test')</script>` | Script runs in browser | Medium | step5-xss |

## Remediation Recommendations
| Vulnerability | Fix applied | Retest proof |
|---|---|---|
| Broken Access Control | Server allows only the student's ID | step3-fixed |
| SQL Injection | Parameterized query | step4-fixed |
| Reflected XSS | Escaped output with `html.escape` | step5-fixed |

## Further improvements
- Use real login sessions to check who owns each record.
- Store passwords as salted hashes.
- Send login details using POST over HTTPS.
- ## Demo Walkthrough
1. Ran the weak version (`app_before.py`) on my own laptop.
2. Changed `id=1` to `id=2` and saw the admin's note. (step3-access-control)
3. Entered `admin' --` and logged in without a password. (step4-sqli)
4. Entered a script in the search box and a popup appeared. (step5-xss)
5. Ran the fixed version (`app.py`).
6. Repeated the tests: access was denied, login failed and the script showed as plain text. (step3-fixed, step4-fixed, step5-fixed)
