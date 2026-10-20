from playwright.sync_api import Page, expect, sync_playwright, Playwright

def test_new_tabs(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page1 = context.new_page()
    page1.goto('https://testautomationpractice.blogspot.com/')
    page1.on('page', lambda tab: tab.wait_for_load_state())
    page1.locator('button:has-text("New Tab")').click()
    page1.wait_for_timeout(5000)

    all_pages = context.pages
    print('Total Tabs:',len(all_pages))
    print(all_pages[0].url,' have title of Main Tab:', all_pages[0].title())
    print(all_pages[1].url,'have title of Sub Tab:', all_pages[1].title())