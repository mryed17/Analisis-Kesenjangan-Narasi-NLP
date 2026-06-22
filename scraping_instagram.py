import os
import time

from dotenv import load_dotenv

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# =====================================
# LOAD ENV
# =====================================

load_dotenv()

USERNAME = os.getenv("IG_USERNAME")
PASSWORD = os.getenv("IG_PASSWORD")

print("=" * 50)
print("USERNAME :", USERNAME)
print("PASSWORD :", "*" * len(PASSWORD))
print("=" * 50)

# =====================================
# BUKA CHROME
# =====================================

driver = webdriver.Chrome()

driver.maximize_window()

wait = WebDriverWait(driver, 30)

# =====================================
# HALAMAN LOGIN
# =====================================

driver.get("https://www.instagram.com/accounts/login/")

print("Membuka halaman login...")

# =====================================
# INPUT USERNAME
# =====================================

username_input = wait.until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "input[name='email']")
    )
)

# =====================================
# INPUT PASSWORD
# =====================================

password_input = wait.until(
    EC.visibility_of_element_located(
        (By.CSS_SELECTOR, "input[name='pass']")
    )
)

print("Textbox ditemukan.")

# =====================================
# ISI USERNAME DAN PASSWORD
# =====================================

username_input.clear()
username_input.send_keys(USERNAME)

password_input.clear()
password_input.send_keys(PASSWORD)

print("Username & Password berhasil diisi.")

time.sleep(2)

# =====================================
# LOGIN
# =====================================

password_input.send_keys(Keys.ENTER)

print("\nMenunggu proses login...")

# =====================================
# TUNGGU RECAPTCHA SELESAI
# =====================================

while True:

    current_url = driver.current_url.lower()

    if (
        "accounts/login" in current_url
        or "auth_platform/recaptcha" in current_url
        or "recaptcha" in current_url
    ):
        print("Silakan selesaikan reCAPTCHA di browser...")
        time.sleep(3)
        continue

    break

print("\n✅ Login berhasil!")

# =====================================
# BUKA POSTINGAN
# =====================================

post_url = "https://www.instagram.com/p/DZKAdA3mvIH/"

driver.get(post_url)

print("Postingan berhasil dibuka.")

# Tunggu postingan selesai dimuat
time.sleep(5)

print("Postingan selesai dimuat.")

# =====================================
# CARI SEMUA SPAN
# =====================================

print("\nMengambil semua span...")

spans = driver.find_elements(
    By.XPATH,
    "//span[@dir='auto']"
)

print(f"Jumlah span ditemukan : {len(spans)}\n")

for i, span in enumerate(spans):

    text = span.text.strip()

    if text != "":

        comments = []

        skip_words = [
            "Reply",
            "See translation",
            "View all",
            "likes",
            "like",
            "June",
            "May",
            "April"
        ]

        for span in spans:

            text = span.text.strip()

            if text == "":
                continue

            # skip waktu
            if text.endswith("w") or text.endswith("d") or text.endswith("h"):
                continue

            # skip username BBC
            if text.lower() == "bbcindonesia":
                continue

            # skip tombol
            if any(word.lower() in text.lower() for word in skip_words):
                continue

            # skip username
            if (
                    len(text) < 30
                    and " " not in text
                    and "." in text
            ):
                continue

            comments.append(text)

        print("\nJumlah komentar:", len(comments))

        for c in comments:
            print(c)

print("\nProgram selesai.")

time.sleep(120)

import pandas as pd

df = pd.DataFrame(
    comments,
    columns=["komentar"]
)

df.to_csv(
    "komentar_instagram.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCSV berhasil disimpan.")

driver.quit()