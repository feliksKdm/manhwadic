from playwright.sync_api import sync_playwright

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
user_data_dir = r"C:\Users\Feliks\AppData\Local\Google\Chrome\User Data"

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir=user_data_dir,
        executable_path=chrome_path,
        headless=False,
        args=[
            "--profile-directory=Default",
            "--disable-blink-features=AutomationControlled",
        ],
        # иногда помогает от странных падений навигации
        ignore_https_errors=True,
    )

    # ВАЖНО: в persistent context часто уже есть вкладка
    page = context.pages[0] if context.pages else context.new_page()

    page.on("console", lambda m: print("CONSOLE:", m.type, m.text))
    page.on("pageerror", lambda e: print("PAGEERROR:", e))
    page.on("requestfailed", lambda r: print("FAILED:", r.url, r.failure))

    try:
        resp = page.goto("https://senkuro.com", wait_until="domcontentloaded", timeout=60000)
        print("STATUS:", resp.status if resp else None)
    except Exception as e:
        print("GOTO ERROR:", e)

    page.wait_for_timeout(1000000)