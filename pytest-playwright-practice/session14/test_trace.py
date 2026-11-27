from playwright.sync_api import Page, expect, sync_playwright, Playwright

def test_trace(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    # start trace
    context.tracing.start(screenshots = True, snapshots = True)
    page = context.new_page()

    page.goto('https://demoblaze.com/')
    page.locator('#login2').click()
    page.locator('#loginusername').fill('pavanol')
    page.locator('#loginpassword').fill('test@123')
    page.locator('button:has-text("Log in")').click()
    page.wait_for_timeout(3000)
    expect(page.locator('#logout2')).to_be_visible()
    expect(page.locator('#nameofuser')).to_contain_text('Welcome pavanol')

    # stop trace
    context.tracing.stop(path='trace/trace.zip')
    context.close()
    browser.close()