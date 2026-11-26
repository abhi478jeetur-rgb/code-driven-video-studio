import os, time
from playwright.sync_api import sync_playwright

PROFILES_DIR = r"D:\Desktop\donut_portable\Donut-Portable\data\profiles"
WAYFERN_BIN = r"D:\Desktop\donut_portable\Donut-Portable\data\binaries\wayfern\156.0.8078.82\chrome.exe"
PROFILE_ID = "28e95b48-290d-45dc-bf78-d7a0e4daf7e9" # Zenitsu Agatsuma
PROFILE_DIR = os.path.join(PROFILES_DIR, PROFILE_ID, "profile")

with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(
        user_data_dir=PROFILE_DIR,
        executable_path=WAYFERN_BIN,
        headless=True,
        args=["--no-first-run", "--no-default-browser-check"]
    )
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    page.goto("https://muse.ai", timeout=35000)
    page.wait_for_timeout(6000)
    print("Final URL:", page.url)
    print("Final Title:", page.title())
    
    # Check text content of body
    body_text = page.inner_text("body")
    print("Body snippet:\n", body_text[:300])
    ctx.close()
