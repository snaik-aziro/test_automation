# Amazon India Playwright UI Automation

Complete Python-based UI automation framework for the Amazon India login experience, built with:

- **Playwright** for browser automation
- **Pytest** for execution and reporting
- **Page Object Model (POM)** for maintainable test design

The suite validates the public login page at https://www.amazon.in/ using realistic negative scenarios so it is safe to run without production credentials.

---

## Prerequisites

- Python 3.10+
- Google Chrome/Chromium (Playwright will download a compatible build)
- `pip` with virtual environment support (recommended: `python -m venv .venv && source .venv/bin/activate`)

---

## Getting Started

1. **Install dependencies**

   ```bash
   pip install -e .
   playwright install
   ```

2. **Copy environment template**

   ```bash
   cp .env.example .env
   ```

   Optionally set `AMAZON_USERNAME` and `AMAZON_PASSWORD` if you want to attempt real logins (the default tests only cover anonymous flows).

3. **Run the tests**

   ```bash
   pytest
   # or headed mode
   HEADLESS=false pytest -s
   ```

4. **View the HTML report**

   After a run, open `reports/playwright-report.html` in your browser.

---

## Project Structure

```
.
├── data/
│   └── login_test_data.json       # Negative test fixtures
├── reports/                       # pytest-html output (git-kept)
├── src/amazon_framework/
│   ├── config/settings.py         # Environment + defaults
│   ├── pages/                     # Page objects (Base, Landing, Login)
│   └── utils/data_loader.py       # Fixture utilities
├── tests/
│   ├── conftest.py                # Playwright/POM fixtures
│   └── test_login_page.py         # UI scenarios
├── .env.example                   # Copy to .env for local overrides
└── pyproject.toml                 # Dependencies + pytest config
```

---

## Extending the Framework

- Add new Page Objects under `src/amazon_framework/pages`.
- Share component logic in `BasePage` to keep tests terse.
- Store additional datasets in `data/` and load them through `JsonDataLoader`.
- Tag new tests with `@pytest.mark.ui` (already configured) and introduce suites such as `@pytest.mark.smoke`.

---

## Troubleshooting

- **Playwright browsers missing**: rerun `playwright install`.
- **Selectors updated by Amazon**: adjust the relevant POM class to keep tests stable.
- **Dynamic content timing**: tweak `PLAYWRIGHT_TIMEOUT` or `SLOW_MO_MS` in `.env`.

Happy testing! 🧪