from playwright.sync_api import Page, expect, sync_playwright, Playwright
import time, datetime

def test_screenshot(page:Page):
    page.goto('https://demowebshop.tricentis.com/')
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    timestamp1 = str(int(time.time()))

    # page screenshot(partially/visible)
    page.screenshot(path='screenshots/home.png')
    page.wait_for_timeout(3000)
    page.screenshot(path=f'screenshots/home_datetime_{timestamp}.png')
    page.wait_for_timeout(3000)
    page.screenshot(path=f'screenshots/home1_{timestamp1}.png')
    page.wait_for_timeout(3000)

    # FullPage screenshot
    page.screenshot(path=f'screenshots/home_full_{timestamp1}.png', full_page = True)
    page.wait_for_timeout(3000)

    # screenshot of Element/specific section of page
    logo = page.locator('img[alt="Tricentis Demo Web Shop"]')
    logo.screenshot(path=f'screenshots/logo_{timestamp}.png')
    page.wait_for_timeout(3000)
    products = page.locator('.product-grid.home-page-product-grid')
    products.screenshot(path=f'screenshots/products_{timestamp}.png')