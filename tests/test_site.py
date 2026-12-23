import os
import pathlib

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

SITE_URL = os.environ.get("SITE_URL", "http://cicd-staging")
RESULTS = pathlib.Path(os.environ.get("RESULTS_DIR", "results"))
ROLL_NUMBER = "FA23-BSE-080"


@pytest.fixture
def page():
    options = webdriver.ChromeOptions()
    options.binary_location = "/usr/bin/chromium"
    # Chromium's own sandbox cannot start inside the test container
    for flag in ("--headless=new", "--no-sandbox", "--disable-dev-shm-usage", "--window-size=1200,900"):
        options.add_argument(flag)
    driver = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=options)
    driver.get(SITE_URL)
    yield driver
    driver.quit()


def test_title_has_roll_number(page):
    assert ROLL_NUMBER in page.title


def test_heading_shows_name_and_roll_number(page):
    assert page.find_element(By.ID, "heading").text == "Muhammad Umais"
    assert ROLL_NUMBER in page.find_element(By.ID, "roll").text


def test_button_shows_message(page):
    status = page.find_element(By.ID, "status")
    assert status.text == ""
    page.find_element(By.ID, "check").click()
    assert status.text == "All tests passed before this page went live."


def test_submitted_text_is_displayed(page):
    page.find_element(By.ID, "note").send_keys("Hello from Selenium")
    page.find_element(By.ID, "submit").click()
    assert page.find_element(By.ID, "shown").text == "You wrote: Hello from Selenium"
    RESULTS.mkdir(parents=True, exist_ok=True)
    assert page.save_screenshot(str(RESULTS / "text-box.png"))


def test_empty_text_is_not_submitted(page):
    page.find_element(By.ID, "submit").click()
    assert page.find_element(By.ID, "shown").text == ""
