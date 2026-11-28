from playwright.sync_api import Page, expect, Playwright
import pytest

search_items = ['laptop', 'Gift card', 'smartphone', 'monitor']

@pytest.mark.parametrize('item',search_items)
def test_search_items(item,page:Page):
    page.goto('https://demowebshop.tricentis.com/')
    page.wait_for_timeout(5000)
    page.locator('#small-searchterms').fill(item)
    page.locator('input[value="Search"]').click()
    
    result= page.locator('h2 a').nth(0)
    expect(result).to_contain_text(item,ignore_case=True)