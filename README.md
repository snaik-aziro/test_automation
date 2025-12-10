# Amazon India UI Automation

Playwright + Pytest UI automation framework that validates the Amazon India login experience using the Page Object Model (POM) pattern.

## Project layout

```
amazon_ui_automation/
  config.py              # Runtime configuration helpers
  pages/
    base_page.py         # Shared Playwright helpers
    login_page.py        # Amazon login POM
requirements.txt         # Python dependencies
pytest.ini               # Pytest configuration
tests/
  conftest.py            # Browser + page fixtures
  test_login_page.py     # Four headed login tests
```

## Getting started

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ~/.local/bin/playwright install --with-deps chromium
   ```

2. **Run the suite (headed by default)**
   On a machine with a display server:
   ```bash
   python -m pytest
   ```

   On a headless Linux VM, wrap the command with `xvfb-run` to emulate a display while still exercising the headed browser build:
   ```bash
   xvfb-run -a python -m pytest
   ```

3. **Optional flags**
   - `--headless`: run without a visible browser (defaults to headed)
   - `--slowmo <ms>`: inject delay between actions (defaults to `75`)

## Test coverage

The suite currently verifies that:
- Key login CTA elements (Amazon logo and the Continue button) are visible on load.
- Submitting the form without an identifier produces the required validation copy.
- Invalid email formats trigger the inline email validation alert.
- The country code prompt defaults to the India dialing prefix (`+91`).

Each test uses isolated browser contexts for reliability. Update or extend the POM and fixtures to add new pages or flows.
