from playwright.sync_api import Page, expect, sync_playwright, Playwright

def test_flaky(page:Page):
    page.goto('https://demoblaze.com/')
    page.wait_for_timeout(5000)
    page.locator('#login2').click()
    page.locator('#loginusername').fill('pavanol')
    page.locator('#loginpassword').fill('test@123')
    page.locator('button:has-text("Log in")').click()
    page.wait_for_timeout(15000)
    expect(page.locator('#logout2')).to_be_visible()
    expect(page.locator('#nameofuser')).to_contain_text('Welcome pavanol')