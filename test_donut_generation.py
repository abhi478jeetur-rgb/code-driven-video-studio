import os, time
from playwright.sync_api import sync_playwright

PROFILES_DIR = r"D:\Desktop\donut_portable\Donut-Portable\data\profiles"
WAYFERN_BIN = r"D:\Desktop\donut_portable\Donut-Portable\data\binaries\wayfern\156.0.8078.82\chrome.exe"
PROFILE_ID = "28e95b48-290d-45dc-bf78-d7a0e4daf7e9" # Zenitsu Agatsuma
PROFILE_DIR = os.path.join(PROFILES_DIR, PROFILE_ID, "profile")
if not os.path.exists(PROFILE_DIR):
    PROFILE_DIR = os.path.join(PROFILES_DIR, PROFILE_ID)

print(f"Launching Donut Profile [Zenitsu Agatsuma] from {PROFILE_DIR}...")

with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(
        user_data_dir=PROFILE_DIR,
        executable_path=WAYFERN_BIN,
        headless=True,
        args=["--no-first-run", "--no-default-browser-check", "--disable-blink-features=AutomationControlled"]
    )
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    page.goto("https://muse.ai", wait_until="domcontentloaded", timeout=30000)
    time.sleep(4)
    print("Page Title:", page.title())
    print("Page URL:", page.url)
    
    # Take screenshot to verify logged in state
    screenshot_path = r"d:\Desktop\2D illustration maker\donut_zenitsu_screen.png"
    page.screenshot(path=screenshot_path)
    print(f"Screenshot saved to: {screenshot_path}")
    ctx.close()
