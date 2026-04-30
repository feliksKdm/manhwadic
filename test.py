from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir=r"C:\Users\Feliks\AppData\Local\Google\Chrome\User Data",
        channel="chrome",
        headless=False,
        args=["--profile-directory=Default"]
    )

    page = context.new_page()
    page.goto("https://senkuro.com")

    page.wait_for_timeout(1000000)




# Source - https://stackoverflow.com/a/69743305
# Posted by Kayce Basques
# Retrieved 2026-03-05, License - CC BY-SA 4.0

# from playwright.sync_api import sync_playwright
# import os
# user_dir = '/tmp/playwright'

# if not os.path.exists(user_dir):
#   os.makedirs(user_dir)

# with sync_playwright() as p:
#     browser = p.chromium.launch_persistent_context(user_dir, headless=False)
#     page = browser.new_page()
#     page.goto('https://playwright.dev/python', wait_until='domcontentloaded')
        
#     page.wait_for_timeout(1000000)