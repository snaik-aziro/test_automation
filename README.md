# Amazon India Playwright Automation

Python-based UI automation framework that exercises the Amazon India login experience using Playwright, Pytest, and the Page Object Model (POM) design pattern.

## Tech Stack
- Python 3.11+
- Playwright sync API
- Pytest + custom fixtures
- Page Object Model abstractions
- `.env` driven configuration & logging utilities

## Project Layout
```
amazon_automation/
  config/          # Settings and environment-aware configuration
  pages/           # POM classes (Base, Home, Login)
  utils/           # Shared helpers such as logger
tests/
  conftest.py      # Playwright + Pytest fixtures
  test_login.py    # UI regression suite for login flows
.env.example        # Template for environment variables
pytest.ini          # Pytest defaults (paths, verbosity)
requirements.txt    # Python dependencies
```

## Getting Started
1. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```
3. **Configure environment variables**
   ```bash
   cp .env.example .env
   # update credentials & runtime options as needed
   ```

## Running the Tests
```bash
pytest
```
Key scenarios covered:
- Invalid username attempts display the correct error banner.
- Blank username submissions trigger inline validation messaging.

Set `HEADLESS=false` (in `.env`) to observe the browser, or adjust `PLAYWRIGHT_SLOW_MO` to slow interactions for debugging.

## Extending the Framework
- Add new page objects to `amazon_automation/pages`.
- Store test data or constants under `amazon_automation/config`.
- Share utilities (API clients, reporting hooks, etc.) through `amazon_automation/utils`.
- Use Pytest markers/fixtures in `tests/conftest.py` to compose complex flows or parallelize across contexts.

## Troubleshooting
- Ensure `playwright install` has been run after dependency installation.
- When tests fail, consult `logs/test.log` or the screenshots generated in `screenshots/`.
