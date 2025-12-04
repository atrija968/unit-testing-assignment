import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import time
import multiprocessing
import requests
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from app.app import app, store

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 5001  # run test server on different port

def run_server():
    # Important: disable reloader
    app.run(host=SERVER_HOST, port=SERVER_PORT, use_reloader=False)

@pytest.fixture(scope="module")
def server():
    # clear store and start server process
    store.clear()
    p = multiprocessing.Process(target=run_server, daemon=True)
    p.start()
    # wait for server to start
    for _ in range(20):
        try:
            requests.get(f"http://{SERVER_HOST}:{SERVER_PORT}/")
            break
        except Exception:
            time.sleep(0.3)
    else:
        p.terminate()
        pytest.skip("Server didn't start")
    yield f"http://{SERVER_HOST}:{SERVER_PORT}"
    p.terminate()
    p.join(timeout=1)
    store.clear()

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Selenium Manager handles the driver — no ChromeDriverManager needed
    driver = webdriver.Chrome(options=options)

    yield driver
    driver.quit()



def test_add_item_through_ui(server, driver):
    url = server + "/"
    driver.get(url)
    # ensure page loaded
    assert "Items" in driver.page_source

    name_input = driver.find_element(By.ID, "name")
    add_btn = driver.find_element(By.ID, "add")

    name_input.send_keys("selenium-item")
    add_btn.click()

    # wait for the new item to appear (simple polling)
    end = time.time() + 5
    found = False
    while time.time() < end:
        items = driver.find_elements(By.CSS_SELECTOR, "#items li")
        texts = [i.text for i in items]
        if "selenium-item" in texts:
            found = True
            break
        time.sleep(0.2)

    assert found, f"Added item not found. Items: {texts}"
