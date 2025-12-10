# Amazon India Playwright UI Automation

End-to-end UI automation framework for the Amazon India login experience, built with Python, Playwright, Pytest, and the Page Object Model (POM) pattern.

## Features
- Playwright sync API with configurable browser/headless/trace settings
- Page Object Model for the Amazon home and login pages
- Re-usable Pytest fixtures for settings, browser/context lifecycle, and page objects
- Sample data providers plus optional credential injection via `.env`
- Ready-to-use reporting hooks (trace/video artifacts, `pytest-html` compatible)

## Project Structure
```
.
├── config/
│   └── settings.py         # Centralised runtime configuration
├── tests/
│   ├── conftest.py         # Pytest + Playwright fixtures
│   ├── data/
│   │   └── login_data.py   # Test data helpers
│   ├── pages/
│   │   ├── base_page.py
│   │   ├── home_page.py
│   │   └── login_page.py
│   └── test_amazon_login.py
├── requirements.txt
├── pytest.ini
├── .env.example            # Copy to .env for secrets/config
└── README.md
```

## Getting Started
1. **Install dependencies**
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   playwright install chromium
   ```
2. **Configure environment (optional)**
   ```bash
   cp .env.example .env
   # populate AMZN_USER_EMAIL / AMZN_USER_PASSWORD if you want to run the optional login marker
   ```

## Configuration
All runtime options are defined in `config/settings.py` and can be overridden via environment variables (prefixed with `AMZN_`). Key fields:

| Variable | Default | Description |
| --- | --- | --- |
| `AMZN_BASE_URL` | `https://www.amazon.in/` | Target environment |
| `AMZN_BROWSER_NAME` | `chromium` | `chromium`, `firefox`, or `webkit` |
| `AMZN_HEADLESS` | `true` | Run browser without UI |
| `AMZN_SLOW_MO_MS` | `0` | Adds delay between actions (useful for debugging) |
| `AMZN_TRACE` | `retain-on-failure` | Playwright tracing mode |
| `AMZN_VIDEO` | `off` | Video capture mode |
| `AMZN_USER_EMAIL/PASSWORD` | _empty_ | Optional real credentials for the `login` test marker |

## Running Tests
- Run the default login smoke suite:
  ```bash
  pytest
  ```
- Execute only tests that require real credentials (skipped unless `AMZN_USER_EMAIL` is set):
  ```bash
  pytest -m login
  ```
- Generate an HTML report:
  ```bash
  pytest --html=artifacts/report.html --self-contained-html
  ```

## Extending the POM
1. Create a new page object in `tests/pages/` that inherits from `BasePage`.
2. Add high-level actions rather than raw selectors in your tests.
3. Wire up new fixtures or helper functions in `tests/conftest.py`.

## Troubleshooting
- **Selectors change**: Update the relevant page object constants to keep tests stable.
- **Blocked by CAPTCHA/OTP**: Amazon may gate logins; keep the credential-based test optional (`-m login`).
- **Tracing/video not generated**: Ensure `artifacts/` is writeable and set `AMZN_TRACE`/`AMZN_VIDEO`.