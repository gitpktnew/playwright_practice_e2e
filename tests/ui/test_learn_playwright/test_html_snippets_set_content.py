from playwright.sync_api import Page, expect
from logging import info
import re
import pytest
from datetime import datetime

"""
Using page.set_content, we can actually test small html snippets
"""
def test_iFrame_from_html_snippet(page: Page):
    page.set_content("""
        <button>Submit</button>
        <iframe title="Outer Frame" srcdoc="
            <button>Submit</button>
            <iframe title='Inner Frame' srcdoc='
                <label>OTP Code <input type=&quot;text&quot; /></label>
                <button>Submit</button>
            '></iframe>
        "></iframe>
    """)

    # get the inner iFrame encapsulated in an outer iFrame container
    inner_iframe = (
        page.frame_locator("iframe[title='Outer Frame']")
        .frame_locator("iframe[title='Inner Frame']")
    )

    # get the input box to fill the otp code into
    inner_iframe.get_by_label("OTP Code ").fill("123234")
    # submit
    inner_iframe.get_by_role("button", name="Submit").click()
    # verify
    expect(inner_iframe.get_by_label("OTP Code ")).to_have_value("123234")

# Get an inner list element
def test_get_inner_list_element(page: Page):
    page.set_content("""
        <ul>
        <li>Coffee</li>
        <li>Tea
            <ul>
            <li>Black tea</li>
            <li>Green tea</li>
            </ul>
        </li>
        <li>Milk</li>
        </ul>
    """)

    blak_t = page.get_by_text("Tea").get_by_text("Black tea")
    # blak_t = page.get_by_role("listitem").filter(has_text="Tea").filter(has_text="Black tea")
    val = blak_t.all_inner_texts()
    info(f"The list item value is: {val}")

# test the html code snippets by locator based on Role
@pytest.mark.ui
class TestLocateByRole:
    def test_role_1(self, page: Page):
        page.set_content("""
        <button>Sign in</button>
        """)
        page.get_by_role("button", name="Sign in").click()

    def test_role_2(self, page: Page):
        page.set_content("""
        <button>Sign in</button>
        """)
        locator = page.get_by_role("button", name="Sign in")
        locator.hover()
        locator.click()

    def test_role_3(self, page: Page):
        page.set_content("""
        <h3>Sign up</h3>
        <label>
            <input type="checkbox" /> Subscribe
        </label>
        <br/>
        <button>Submit</button>
        """)
        expect(page.get_by_role("heading", name="Sign up")).to_be_visible()
        page.get_by_label("Subscribe").check()
        page.get_by_role("button", name=re.compile("submit", re.IGNORECASE)).click()
        expect(page.get_by_label("Subscribe")).to_be_checked()

# test based on locator labels
@pytest.mark.ui
class TestLocateByLabel:
    def test_label_1(self, page: Page):
        page.set_content("""
        <label>Password <input type="password" /></label>
        """)
        expect(page.get_by_label("Password")).to_be_visible()
        page.get_by_label("Password").fill("Elkjsdt1")
        expect(page.get_by_label("Password")).to_have_value("Elkjsdt1")

# test based on locator placeholder
@pytest.mark.ui
class TestLocateByPlaceholder:
    @pytest.mark.parametrize(
            "email",["test1@example.com", "test2@example.com"])
    def test_placeholder_1(self, email: str, page: Page):
        page.set_content("""
        <input type="email" placeholder="name@example.com" />
        """)
        expect(page.get_by_placeholder("name@example.com")).to_be_visible()
        page.get_by_placeholder("name@example.com").fill(email)
        expect(page.get_by_placeholder("name@example.com")).\
            to_have_value(email)
        info(f"\nVerified for {email:}\n")

    # get specific test case id related to each parameter
    @pytest.mark.parametrize(
            "email",
            [pytest.param("test1@example.com", id="PersonalEmail"), 
             pytest.param("test2@example.com", id="CompanyEmail")]
            )
    def test_placeholder_2(self, email: str, page: Page):
        page.set_content("""
        <input type="email" placeholder="name@example.com" />
        """)
        expect(page.get_by_placeholder("name@example.com")).to_be_visible()
        page.get_by_placeholder("name@example.com").fill(email)
        expect(page.get_by_placeholder("name@example.com")).\
            to_have_value(email)
        info(f"\nVerified for {email:}\n")

# test based on locator text
class TestLocateByText:
    def test_text_1(self, page: Page):
        page.set_content("""
        <span>Welcome, John</span>
        """)
        expect(page.get_by_text(re.compile("welcome, john", re.IGNORECASE), exact=True)).to_be_visible()
        info(f"The element contains the text: \
             {page.get_by_text(\
            re.compile("welcome, john", re.IGNORECASE), exact=True)\
            .all_inner_texts()}")


# test based on locator alt text
class TestLocateByAltText:
    def test_alt_text(self, page: Page):
        page.set_content("""
        <img alt="playwright logo" src="/img/playwright-logo.svg" width="100" />
        """)
        expect(page.get_by_alt_text("playwright logo", exact=True)).to_be_visible()
        page.get_by_alt_text("playwright logo", exact=True).click()

# test based on locator title
class TestLocateByTitle:
    def test_title(self, page: Page):
        page.set_content("""
        <span title='Issues count'>25 issues</span>
        """)
        expect(page.get_by_title("Issues count", exact=True)).to_be_visible()
        expect(page.get_by_title("Issues count", exact=True)).to_have_text("25 issues")

# test based on filter
class TestFilter:
    def test_filter_1(self, page: Page):
        page.set_content("""
        <ul>
            <li>
                <h3>Product 1</h3>
                <button>Add to cart</button>
            </li>
            <li>
                <h3>Product 2</h3>
                <button>Add to cart</button>
            </li>
        </ul>
        """)
        prod_2 = page.get_by_role("listitem").filter(has_text="Product 2")
        expect(prod_2.get_by_role("button", name="Add to cart")).to_be_visible()
        prod_2.get_by_role("button", name="Add to cart").click()

    # filter by children/descendant
    def test_filter_2(self, page: Page):
        page.set_content("""
        <ul>
            <li>
                <h3>Product 1</h3>
                <button>Add to cart</button>
            </li>
            <li>
                <h3>Product 2</h3>
                <button>Add to cart</button>
            </li>
        </ul>
        """)
        page.get_by_role("listitem").filter(\
            has=page.get_by_role("heading", \
            name=re.compile("product 2", re.IGNORECASE))).get_by_role(\
            "button", name=re.compile("add to cart", re.IGNORECASE)).click()

    # filter by children/descendant, checking "has_not"
    def test_filter_3(self, page: Page):
        page.set_content("""
        <ul>
            <li>
                <h3>Product 1</h3>
                <button>Add to cart</button>
            </li>
            <li>
                <h3>Product 2</h3>
                <button>Add to cart</button>
            </li>
        </ul>
        """)
        el = page.get_by_role("listitem").filter(\
            has_not=page.get_by_role("heading", name="Product 2"))
        expect(el.get_by_role("heading")).to_have_text("Product 1")

# test the element only based on visibility
class TestBasedOnVisibility:
    def test_visibility(self, page: Page):
        page.set_content("""
        <button style='display: none'>Invisible</button>
        <button>Visible</button>
        """)
        info(f"The number of buttons visible \
             {page.get_by_role("button").count()}")
        el = page.get_by_role("button")
        el.click()
        expect(el).to_have_accessible_name("Visible")

# Test chaining of filters
class TestFilterChaining:
    def test_filter_chaining(self, page: Page):
        page.set_content("""
        <ul>
            <li>
                <div>John</div>
                <div><button>Say hello</button></div>
            </li>
            <li>
                <div>Mary</div>
                <div><button>Say hello</button></div>
            </li>
            <li>
                <div>John</div>
                <div><button>Say goodbye</button></div>
            </li>
            <li>
                <div>Mary</div>
                <div><button>Say goodbye</button></div>
            </li>
        </ul>
        """)
        all_list_elements = page.get_by_role("listitem")
        subset_list_el = all_list_elements.filter(has_text="Mary")
        specific_button_el = subset_list_el.filter(\
            has=page.get_by_role("button", name="Say goodbye"))
        specific_button_el.screenshot(path=f"screenshots/screenshot1{datetime.now()}.png")
        specific_button_el.click()