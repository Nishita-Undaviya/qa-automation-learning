from playwright.sync_api import Page, expect, sync_playwright, Playwright

def test_multi_pages(playwright:Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto('https://testautomationpractice.blogspot.com/')

    def handle_pages(multi_pages):
        multi_pages.wait_for_load_state()

    page.on('popup',handle_pages)

    page.locator('#PopUp').click()
    page.wait_for_timeout(5000)
    all_pages = context.pages
    print("Total No. of pages:", len(all_pages))
    for p in all_pages:
        print("Page",p.url,'have title:',p.title())
        if 'Playwright' in p.title():
            p.locator('.getStarted_Sjon').click()
            p.wait_for_timeout(5000)
            expect(p).to_have_title('Installation | Playwright')
            p.close()

    page.wait_for_timeout(5000)
    context.close()
    browser.close()