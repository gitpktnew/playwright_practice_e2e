import pytest
from playwright.sync_api import Page, expect
import re
from logging import info, debug, error
import time

def test_check_page_loading(page: Page):
    page.goto("https://playwrightlab.github.io/index.html")
    expect(page).to_have_title(re.compile("PlayLab"))

# Filling a form and submit
def test_fill_form(page: Page):
    page.goto("https://playwrightlab.github.io/index.html")
    expect(page).to_have_title(re.compile("PlayLab"))
    info("Loaded the page successfully!")

    # Fill the form
    page.get_by_test_id("input-fullname").fill("Shyam Prasad")
    page.get_by_label("email").fill("shyam@example.com")
    page.get_by_test_id("input-password").fill("kjh$12@jk")
    page.get_by_role("textbox", name="phone").fill("+1(476)123-9875")
    page.get_by_test_id("input-dob").fill("2008-05-15")
    page.get_by_test_id("select-country").select_option("United States")
    page.get_by_test_id("radio-male").check()
    page.get_by_test_id("check-js").check()
    page.get_by_test_id("check-python").check()
    page.get_by_placeholder("Tell us about yourself...").fill(f"""\
    I am just trying to learn playwright,
    And it seems a bit challenging.
    However, I am sure I will overcome this
    """)
    page.get_by_test_id("check-terms").check()
    page.get_by_test_id("btn-register").click()

    expect(page.get_by_test_id("form-success")).to_contain_text("Registration successful! Welcome aboard.")
    info("Form is successfully submitted!")

# Testing different dropdowns
@pytest.mark.ui
class TestDropDownMenu:
    # Test Custom drop down
    def test_custom_drop_down(self, page: Page):
        page.goto("https://playwrightlab.github.io/index.html")
        expect(page).to_have_title(re.compile("PlayLab"))
        info("Loaded the page successfully!")

        # select from a Custom Dropdown
        expect(page.get_by_test_id("custom-dropdown")).to_contain_text("Choose priority...")
        page.get_by_test_id("custom-dropdown-trigger").click()
        page.get_by_test_id("custom-opt-high").click()
        expect(page.get_by_test_id("custom-dropdown")).to_contain_text("High")

        # Collecting all drop down menu items
        page.get_by_test_id("custom-dropdown-trigger").click()
        # page.get_by_test_id("custom-dropdown-menu").locator("li").get_by_text("Critical").click()
        # expect(page.get_by_test_id("custom-dropdown")).to_contain_text("Critical")
        menu_items = page.get_by_test_id("custom-dropdown-menu").locator("li")
        menu_items.first.wait_for(state="visible")
        all_items = menu_items.all_inner_texts()
        info(f"The drop down menu items are: {all_items}")

    # Test Searchable Dropdown
    def test_searchable_drop_down(self, page: Page):
        page.goto("https://playwrightlab.github.io/index.html")
        expect(page).to_have_title(re.compile("PlayLab"))
        info("Loaded the page successfully!")

        expect(page.get_by_test_id("searchable-dropdown-input")).to_be_visible()
        page.get_by_test_id("searchable-dropdown-input").click()
        page.get_by_test_id("searchable-dropdown-input").fill("Paris")
        page.get_by_test_id("searchable-dropdown-menu").locator("li").get_by_text("Paris").click()
        expect(page.get_by_test_id("searchable-dropdown-input")).to_have_value("Paris")

        # get all the list items
        menu_items = page.get_by_test_id("searchable-dropdown-menu").locator("li")
        items = menu_items.all_inner_texts()
        info(f"The menu items are as follows: {items}")

    # Test Grouped Options Dropdown
    def test_grouped_options_drop_down(self, page: Page):
        page.goto("https://playwrightlab.github.io/index.html")
        expect(page).to_have_title(re.compile("PlayLab"))
        info("Loaded the page successfully!")

        # page.get_by_test_id("grouped-select").click()
        # optgroup_truck = page.get_by_test_id("grouped-select").locator("optgroup").get_by_label("Trucks")
        # optgroup_truck.locator("option").get_by_test_id("opt-semi").click()
        page.get_by_test_id("grouped-select").select_option("semi")
        expect(page.get_by_test_id("grouped-select")).to_have_value("semi")

        # Get all options
        menu_items = page.get_by_test_id("grouped-select").locator("optgroup").locator("option")
        items = menu_items.all_inner_texts()
        info(f"All items: {items}")   



