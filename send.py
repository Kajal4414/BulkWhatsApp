#!/usr/bin/env python3
"""WhatsApp Bulk Sender with Auto-Send"""

import time, os, sys

NUMBERS_FILE = "numbers.txt"
MESSAGE = "Your appointment is coming up on 12/1 at 3pm"
DELAY = 5
WAIT_TIME = 3

print("\n" + "="*70)
print("📱 WhatsApp Bulk Message Sender")
print("="*70)

# Check file
if not os.path.exists(NUMBERS_FILE):
    print(f"❌ {NUMBERS_FILE} not found!"); sys.exit(1)

# Read numbers
with open(NUMBERS_FILE, 'r', encoding='utf-8') as f:
    numbers = [l.strip() for l in f if l.strip() and not l.startswith('#')]

if not numbers:
    print("❌ No numbers found!"); sys.exit(1)

print(f"\n✓ Numbers: {len(numbers)}")
print(f"✓ Message: '{MESSAGE}'")
print(f"✓ Delay: {DELAY}s")

# Load modules
print("\n⏳ Loading modules...")
try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.options import Options
except ImportError:
    print("❌ Install: pip3 install selenium"); sys.exit(1)

print("✓ Loaded\n🌐 Opening WhatsApp Web...\n" + "="*70 + "\n")

# Setup Chrome
chrome_options = Options()
chrome_options.add_argument(f"user-data-dir={os.path.expanduser('~')}/.whatsapp_chrome_profile")
chrome_options.add_argument("--no-first-run")
chrome_options.add_argument("--no-default-browser-check")

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://web.whatsapp.com")

print("⏳ Waiting for WhatsApp Web to load...")
print("   (If you see QR code, scan it now!)\n")

# Wait for chat to be ready
try:
    WebDriverWait(driver, 60).until(
        EC.presence_of_element_located((By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'))
    )
    print("✓ WhatsApp Web loaded!\n" + "="*70 + "\n")
except:
    print("❌ Failed to load WhatsApp Web!"); driver.quit(); sys.exit(1)

success, failed, failed_list = 0, 0, []

# Import for URL encoding
from urllib.parse import quote

for i, num in enumerate(numbers, 1):
    if not num.startswith('+'): num = '+' + num
    print(f"[{i}/{len(numbers)}] {num}...", end=' ', flush=True)

    try:
        # Use JavaScript navigation to avoid full page reload (after first load)
        chat_url = f"https://web.whatsapp.com/send?phone={num.replace('+', '')}&text={quote(MESSAGE)}"

        if i == 1:
            # First time: normal navigation
            driver.get(chat_url)
            time.sleep(4)
        else:
            # Subsequent: use JS to avoid reload
            driver.execute_script(f"window.location.href = '{chat_url}';")
            time.sleep(2)

        # Wait for and click send button
        send_button = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.XPATH, '//button[@aria-label="Send"]'))
        )
        send_button.click()

        print("✓"); success += 1

        if i < len(numbers):
            print(f"    Wait {DELAY}s...")
            time.sleep(DELAY)

    except Exception as e:
        print(f"✗ {str(e)[:50]}"); failed += 1; failed_list.append(num)

print("\n⏳ Closing browser...")
driver.quit()

print("\n" + "="*70)
print(f"📊 SUMMARY: {len(numbers)} total | ✓ {success} | ✗ {failed}")
if failed_list:
    print("\nFailed:"); [print(f"  • {n}") for n in failed_list]
print("="*70 + "\n✅ Done!\n")
