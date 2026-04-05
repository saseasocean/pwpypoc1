# Playwright Python POM Framework

This is a complete, production-ready Playwright Python framework using Page Object Model (POM) pattern.

## Architecture

```
Test Layer (pytest)
    ↓
Page Object Layer (POM)
    ↓
Base Page Layer (shared methods)
    ↓
Playwright API
    ↓
Browser (Chromium/Firefox/WebKit)
```

## Setup

1. Create virtual environment:
   ```bash
   python -m venv .venv
   ```

2. Activate virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Mac/Linux: `source .venv/bin/activate`

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Install Playwright browsers:
   ```bash
   playwright install
   ```

5. Configure environment:
   - Copy `.env.example` to `.env`
   - Set your AES_KEY and AES_IV (32-byte key, 16-byte IV)
   - Update BASE_URL, BROWSER, HEADLESS as needed

6. Generate encrypted credentials:
   ```bash
   python config/secrets.py
   ```

## Running Tests

- Run all tests: `pytest`
- Run smoke tests: `pytest -m smoke`
- Run regression tests: `pytest -m regression`

## Reports

- Allure report: `allure serve reports/allure-results`
- HTML report: Open `reports/html/report.html`