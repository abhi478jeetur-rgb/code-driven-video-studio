from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
    page = browser.new_page(viewport={'width': 1280, 'height': 800})
    print('[*] Navigating to https://editor.p5js.org/...')
    page.goto('https://editor.p5js.org/', timeout=60000)
    
    # Wait for loading dot to disappear and main UI to load
    print('[*] Waiting for UI to render...')
    time.sleep(5)
    page.wait_for_selector('button[aria-label="Play sketch"], .play-button, button.sidebar__play-button', timeout=20000)
    print('[+] Editor UI loaded!')
    page.screenshot(path=r'd:\Desktop\2D illustration maker\scratch\p5_editor_screenshot2.png')
    browser.close()
