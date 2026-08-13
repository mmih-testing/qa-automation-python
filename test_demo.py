from playwright.sync_api import Page, expect

def test_google_search (page: Page):
    #1 Navigate to site
    page.goto("https://www.emag.ro/")
    #2 Accept cookies if applicable
    cookie_button = page.get_by_role("button", name="Accept")
    if cookie_button.is_visible():
        cookie_button.click()
    #3 Verify title page
    expect(page).to_have_title("eMAG.ro - Căutarea nu se oprește niciodată")
    #4 Verify logo is visible, choose exact logo
    logo = page.get_by_alt_text("eMAG", exact=True)
    expect(logo).to_be_visible()