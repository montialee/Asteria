from playwright.sync_api import sync_playwright
import os

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()

    # Get the absolute path to the index.html file
    html_file_path = os.path.abspath('index.html')

    page.goto(f'file://{html_file_path}')

    # Screenshot the full page
    page.screenshot(path='jules-scratch/verification/verification.png', full_page=True)

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
