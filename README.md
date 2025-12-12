# Amazon India Playwright Automation

Complete Python UI automation framework for the Amazon India login page, built with Playwright, Pytest, and the Page Object Model (POM) design pattern.

## Why this exists

- **Page Object Model** keeps selectors and flows encapsulated in `pages/amazon_login_page.py`.
- **Pytest fixtures** (see `tests/conftest.py`) spin up browsers, contexts, and page objects with clean isolation.
- **Configurable runtime** through `.env`/environment variables (`config/settings.py`) so the same tests run locally and in CI.
- **Credential-aware tests**: sensitive scenarios are opt-in via the `requires_credentials` marker.

## Project layout

```
.
├── config/            # Typed settings loaded via python-dotenv
├── core/              # Base page + logging helpers
├── pages/             # POM definitions (Amazon login page)
├── tests/             # Pytest suites + fixtures
├── utils/             # Placeholder for future helpers
├── requirements.txt   # Python dependencies
├── pytest.ini         # Pytest defaults and markers
└── .env.example       # Copy to .env and customize
```

## Prerequisites

- Python 3.11+
- Node is **not** required; Playwright ships its own browsers after install.

## Setup

1. **Create a virtualenv**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Install Playwright browsers (one-time)**
   ```bash
   playwright install
   ```
4. **Configure environment**
   ```bash
   cp .env.example .env
   # update base URL, headless/headed, credentials as needed
   ```

## Running tests

- Run the default suite (UI smoke + public login checks):
  ```bash
  pytest
  ```
- Skip scenarios that require credentials (default marker selection):
  ```bash
  pytest -m "not requires_credentials"
  ```
- Execute only the credentialed flow (set `AMAZON_USERNAME`/`AMAZON_PASSWORD` first):
  ```bash
  pytest -m requires_credentials
  ```
- Launch browsers headed (override env): `HEADLESS=false pytest`.

## Configuration reference

| Variable | Purpose | Default |
| --- | --- | --- |
| `BASE_URL` | Amazon host under test | `https://www.amazon.in` |
| `LOGIN_PATH` | Login path appended to base URL | `/ap/signin` |
| `BROWSER` | `chromium`, `firefox`, or `webkit` | `chromium` |
| `HEADLESS` | Run without UI | `true` |
| `SLOW_MO_MS` | Delay between actions (ms) | `0` |
| `DEFAULT_TIMEOUT_MS` | Playwright default timeout | `30000` |
| `VIEWPORT_WIDTH/HEIGHT` | Browser viewport in px | `1280/720` |
| `AMAZON_USERNAME` | Optional credential for password flow | _empty_ |
| `AMAZON_PASSWORD` | Optional credential for password flow | _empty_ |

## Extending the framework

- Add new POMs under `pages/`.
- Reuse `core/base_page.py` helpers for navigation, waits, and expectations.
- Store shared actions/helpers in `utils/`.
- Keep new tests under `tests/` to inherit the out-of-the-box fixtures.