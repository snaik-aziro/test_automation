# Playwright Page Object Model Framework

This repository contains a minimal, fully working Python Playwright automation framework that follows the Page Object Model (POM) pattern and runs on top of `pytest`.

## Prerequisites
- Python 3.11+
- `pip` for dependency management
- Browsers installed via `playwright install`

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install
```

## Running the tests
```bash
pytest
```

Useful options:
- `pytest --browser firefox` – choose `chromium`, `firefox`, or `webkit`
- `pytest --headed` – run with a visible browser window
- `pytest --base-url https://your-app-under-test` – override the default base URL

## Project structure
```
pages/
  base_page.py       # shared page helpers
  example_page.py    # sample page object for https://example.com
tests/
  test_example.py    # sample test using the ExamplePage
conftest.py          # pytest + Playwright fixtures
requirements.txt     # python dependencies
```

## Adding new pages and tests
1. Create a new class in `pages/` that inherits from `BasePage` and defines the locators plus the business actions for that screen.
2. Use dependency-injected fixtures (see `example_page` in `conftest.py`) to provide strongly typed page objects to your tests.
3. Add tests to `tests/` that focus on high-level behavior rather than low-level selectors; selectors stay inside the page objects.