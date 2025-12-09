# Amazon Login Playwright Automation

Automated UI test framework for the Amazon India login workflow, built with Python, Playwright, Pytest, and the Page Object Model (POM) pattern.

## Project Structure

```
config/            # Runtime configuration and environment loading
pages/             # Page Object Model classes
tests/             # Pytest test suites
utils/             # Shared helpers and custom assertions
conftest.py        # Global pytest fixtures (browser, page, data)
requirements.txt   # Python dependencies
.env.example       # Sample environment variables (do not commit .env!)
```

## Prerequisites

- Python 3.11+
- pip / virtualenv
- Chromium browser binaries installed via Playwright

## Setup Instructions

1. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   playwright install --with-deps chromium
   ```

3. **Configure credentials**
   - Copy `.env.example` to `.env`
   - Provide real credentials and any overrides (browser, headless mode, timeouts)
   ```bash
   cp .env.example .env
   # edit .env with your values
   ```

Environment variables:

- `AMAZON_EMAIL` / `AMAZON_PASSWORD`: Valid Amazon account used for successful login tests
- `AMAZON_INVALID_EMAIL` / `AMAZON_INVALID_PASSWORD`: Data for negative tests (defaults provided)
- `BASE_URL`, `BROWSER`, `HEADED`, `SLOW_MO`, `TIMEOUT`: Optional overrides for runtime behavior

## Running Tests

Run the full suite (default headless):
```bash
pytest
```

Run a single test module or function:
```bash
pytest tests/test_amazon_login.py::test_login_with_invalid_email
```

Execute in headed mode (UI visible) by exporting `HEADED=true` or overriding via CLI:
```bash
HEADED=true pytest
```

Artifacts:
- Screenshots for failed tests are stored under `reports/screenshots/`

## Framework Highlights & Best Practices

- **Page Object Model** for maintainable locators and behaviors (`pages/amazon_login_page.py`)
- **Config-driven** via `config/config.py`, loading `.env` automatically
- **Robust fixtures** in `conftest.py` for browser/context/page lifecycle and screenshots on failure
- **Utility helpers** (`utils/helpers.py`) for assertions, logging, and safe credential handling
- **Pytest markers** (`@pytest.mark.ui`) to selectively include/exclude UI suites
- **Explicit waits & logging** baked into `BasePage` for stable interactions

Before committing credentials, ensure `.env` stays untracked (listed in `.gitignore` by default). Use dedicated test accounts with MFA disabled when running the successful login scenario to avoid flaky behavior.
