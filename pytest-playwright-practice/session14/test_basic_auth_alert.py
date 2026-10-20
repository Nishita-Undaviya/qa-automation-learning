from playwright.sync_api import Page, expect, sync_playwright, Playwright

def test_basic_auth_alert(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(http_credentials={'username':'admin', 'password':'password123'})
    page = context.new_page()
    page.goto('https://playwrightlab.github.io/index.html')
    page.locator('#basicAuthBtn').click()
    page.wait_for_timeout(6000)