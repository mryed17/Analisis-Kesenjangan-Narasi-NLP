import requests
from bs4 import BeautifulSoup
import pandas as pd

# =====================================================
# WEB SCRAPING ARTIKEL CNBC INDONESIA
# =====================================================

# URL artikel
url = "https://www.cnbcindonesia.com/news/20260604135924-4-740149/purbaya-sebut-rupiah-masih-dalam-kendali-bi-saat-tembus-rp18000-us-"

# Header agar request terlihat seperti browser
headers = {
    "User-Agent": "Mozilla/5.0"
}

# Mengirim request
response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

# Parsing HTML
soup = BeautifulSoup(response.text, "html.parser")

# =====================================================
# MENGAMBIL JUDUL
# =====================================================

judul = ""

judul_tag = soup.find("h1")

if judul_tag:
    judul = judul_tag.get_text(strip=True)

# =====================================================
# MENGAMBIL TANGGAL
# =====================================================

tanggal = ""

tanggal_tag = soup.find("div", class_="text-cm text-gray")

if tanggal_tag:
    tanggal = tanggal_tag.get_text(strip=True)

# =====================================================
# SUMBER
# =====================================================

sumber = "CNBC Indonesia"

# =====================================================
# MENGAMBIL ISI ARTIKEL
# =====================================================

paragraf = soup.find_all("p")

isi_artikel = []

for p in paragraf:
    teks = p.get_text(strip=True)

    if teks:
        isi_artikel.append(teks)

content = " ".join(isi_artikel)

# =====================================================
# MEMBUAT DATAFRAME
# =====================================================

df = pd.DataFrame({
    "judul": [judul],
    "tanggal": [tanggal],
    "sumber": [sumber],
    "isi_artikel": [content],
    "url": [url]
})

# =====================================================
# MENYIMPAN KE CSV
# =====================================================

df.to_csv(
    "data/artikel_cnbc.csv",
    index=False,
    encoding="utf-8-sig"
)

# =====================================================
# MENAMPILKAN HASIL
# =====================================================

print("\n========== HASIL SCRAPING ==========\n")

print(df)

print("\n✅ Dataset berhasil disimpan di folder:")
print("data/artikel_cnbc.csv")