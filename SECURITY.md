# Security and privacy policy

Credsbanking handles bank statements and loan files, so we take security and privacy
problems seriously.

## Reporting a vulnerability

**Please don't open a public issue.** Report privately through GitHub instead:

1. Go to the repository's **Security** tab.
2. Click **Report a vulnerability** and describe the problem, how to reproduce it, and its impact.

We aim to acknowledge reports within 3 days and to share a fix plan within 10 days.
We will credit you in the release notes unless you'd rather stay anonymous.

## What counts

- Anything that lets someone see another person's application, statement or score.
- Ways to submit a file to the bank queue without the owner's approval.
- Ways for protected attributes (gender, caste category, religion, region) to reach the
  readiness score or the loan file where no scheme requires them.
- Bypassing the officer PIN (`CREDSBANKING_OFFICER_PIN`) or the officer API token.
- Injection, path traversal, or unsafe parsing of uploaded statements and images.
- Secrets (API keys) leaking into logs, the UI or the loan file.

## Supported versions

Only the latest `main` branch is supported while the project is pre-1.0.

## For contributors

- Never commit real bank statements, Aadhaar or PAN numbers, phone numbers or API keys.
  Use the synthetic data in `data/`.
- Keep secrets in environment variables or `.streamlit/secrets.toml` (git-ignored).
- The bank workspace and officer API are **demo grade**: a PIN or bearer token, no user
  accounts. Don't deploy them with real data without proper authentication.
