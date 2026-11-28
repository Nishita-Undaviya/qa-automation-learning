from playwright.sync_api import Page, expect, Playwright
import pytest
import openpyxl

# Read excel file
login_data = []
file = openpyxl.load_workbook('testdata/data.xlsx')
excel_sheet = file.active
for row in excel_sheet.iter_rows(min_row = 2, values_only=True):
    email, passw, valid = row
    login_data.append((str(email or ''), str(passw or ''), str(valid or '')))

file.close()

@pytest.mark.parametrize('email,passw,valid',login_data)
def test_data_driven_login_with_excel(email, passw, valid, page:Page):

    page.goto('https://demowebshop.tricentis.com/')
    page.locator('.ico-register').click()

    page.locator('#gender-female').check()
    page.locator('#FirstName').fill('Vemile')
    page.locator('#LastName').fill('Alexzandor')
    page.locator('#Email').fill('vemile3171@linuzer.com')
    page.locator('#Password').fill('vemile3171')
    page.locator('#ConfirmPassword').fill('vemile3171')
    page.wait_for_timeout(5000)

    page.locator('#register-button').click()
    page.wait_for_timeout(5000)

    error_locator = page.locator(".validation-summary-errors li", has_text="The specified email already exists")

    if error_locator.is_visible():
        page.locator('.ico-login').click()
        page.locator('#Email').fill(email)
        page.locator('#Password').fill(passw)
        page.wait_for_timeout(5000)
        page.locator('.login-button').click()
        page.wait_for_timeout(3000)
        if valid == 'valid':
            logout = page.locator('a[href="/logout"]')
            expect(logout).to_be_visible(timeout=5000)
        else:
            err_msg= page.locator('.validation-summary-errors span')
            expect(err_msg).to_be_visible(timeout=5000)
            expect(page).to_have_url('https://demowebshop.tricentis.com/login')
        
    else:
        page.locator('.ico-logout').click()
        page.wait_for_timeout(5000)
        
        page.locator('.ico-login').click()
        page.locator('#Email').fill(email)
        page.locator('#Password').fill(passw)
        page.wait_for_timeout(5000)
        page.locator('.login-button').click()
        page.wait_for_timeout(3000)
        if valid == 'valid':
            logout = page.locator('a[href="/logout"]')
            expect(logout).to_be_visible(timeout=5000)
        else:
            err_msg= page.locator('.validation-summary-errors span')
            expect(err_msg).to_be_visible(timeout=5000)
            expect(page).to_have_url('https://demowebshop.tricentis.com/login')