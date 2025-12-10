# Amazon India UI Automation Framework

Python-based Playwright framework that exercises the Amazon India login page using the Page Object Model (POM) pattern and pytest for execution.

## Prerequisites

- Python 3.10+
- Google Chrome/Chromium dependencies (install via `playwright install --with-deps` on Linux)

## Setup

1. Create and activate a virtual environment (recommended).
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install --with-deps
   ```
3. Copy `.env.example` to `.env` and update the values if you want to override defaults or run with valid credentials.

## Running the Tests

```bash
pytest
```

Useful options:

- `pytest --headed` – run with a visible browser window
- `pytest --browser firefox` – switch between `chromium`, `firefox`, or `webkit`
- `pytest --slowmo 250` – slow interactions by N ms

## Project Structure

```
.
├── amazon_automation
│   ├── config
│   │   └── settings.py
│   ├── pages
│   │   ├── base_page.py
│   │   ├── home_page.py
│   │   └── login_page.py
│   └── utils
│       └── logger.py
├── tests
│   ├── conftest.py
│   └── test_login_page.py
├── requirements.txt
├── pytest.ini
└── .env.example
```

## Notes

- The login test intentionally uses invalid credentials to assert Amazon's error handling without triggering MFA or real user flows.
- Update `AMZ_USERNAME`/`AMZ_PASSWORD` inside `.env` only if you intend to validate a real account (not recommended for shared environments).
