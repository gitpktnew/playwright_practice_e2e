import pytest
from playwright.sync_api import Page, expect
import re
from logging import warning, info, debug, error

@pytest.mark.ui
class TestDataTablesSortable:
    @pytest.fixture
    def open_page(self, page: Page):
        page.goto("https://playwrightlab.github.io/index.html")
        expect(page).to_have_title(re.compile("PlayLab"))
        yield
    
    # search table
    def test_search_table_find_a_row_using_search_field(self, open_page, page:Page):
        page.get_by_placeholder("Search users...").fill("Diana Prince")
        row_items = page.get_by_test_id("data-table").locator("tbody tr").locator("td")
        items = row_items.all_inner_texts()
        info(f"The row items are: {items}")

    def test_search_table_edit_row(self, open_page, page:Page):
        page.get_by_placeholder("Search users...").fill("Diana Prince")
        row_items = page.get_by_test_id("data-table").locator("tbody tr").locator("td")
        row_items.get_by_title("Edit").click()
        expect(page.get_by_role("dialog")).to_be_visible()
        
        # method-1 (with out using data testid but using class name which may make it a bit flaky)
        # page.get_by_role("dialog").locator(".form-group", has_text="Name").get_by_role("textbox").fill("Diana Prince Test")
        # page.get_by_role("dialog").get_by_role("button", name="Confirm").click()

        # method-2 (using the data testid)
        # page.get_by_test_id("edit-name-input").fill("Diana Prince Test")
        # page.get_by_test_id("modal-confirm").click()

        # method-3 (using strictly element hierarchy - Most stable)
        dialog = page.get_by_role("dialog")
        dialog.locator('input:below(:text-is("Name"))').first.fill("Diana Prince Test")
        page.get_by_role("dialog").get_by_role("button", name="Confirm").click()

        # verify
        page.get_by_placeholder("Search users...").fill("Diana Prince Test")
        row_items = page.get_by_test_id("data-table").locator("tbody tr").locator("td")
        items = row_items.all_inner_texts()
        info(f"The row items are: {items}")

