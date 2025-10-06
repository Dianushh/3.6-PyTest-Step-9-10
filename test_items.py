import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def test_item_has_add_to_basket_button(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)
    button = browser.find_elements_by_css_selector(".btn-add-to-basket")
    assert button, "Add to basket button is missing"