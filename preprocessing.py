import pandas as pd
import re

# =====================================
# MEMBACA DATASET
# =====================================

print("=" * 60)
print("MEMBACA DATASET KOMENTAR INSTAGRAM")
print("=" * 60)

df = pd.read_csv("data/komentar_instagram.csv")

print(df.head())

# =====================================
# AMBIL KOLOM KOMENTAR
# =====================================

komentar = df["komentar"].astype(str)

# =====================================
# DAFTAR YANG AKAN DIHAPUS
# =====================================

remove_exact = [
    "reply",
    "see translation",
    "meta",
    "blog",
    "about",
    "privacy",
    "terms",
    "help",
    "api",
    "jobs",
    "locations",
    "instagram lite",
    "threads",
    "meta verified",
    "english",
    "bbcindonesia"
]

# =====================================
# MEMBERSIHKAN TEKS
# =====================================

def clean_text(text):

    text = text.lower()

    # hapus URL
    text = re.sub(r"http\S+", "", text)

    # hapus www
    text = re.sub(r"www\S+", "", text)

    # hapus mention
    text = re.sub(r"@\w+", "", text)

    # hapus hashtag
    text = re.sub(r"#\w+", "", text)

    # hapus angka
    text = re.sub(r"\d+", "", text)

    # hapus emoji & simbol
    text = re.sub(r"[^\w\s]", " ", text)

    # hapus underscore
    text = text.replace("_", " ")

    # hapus spasi berlebih
    text = re.sub(r"\s+", " ", text).strip()

    return text

# =====================================
# PREPROCESSING
# =====================================

hasil = []

for text in komentar:

    text = clean_text(text)

    if text == "":
        continue

    # skip kata tertentu
    if text in remove_exact:
        continue

    # skip caption BBC
    if "tautan di bio" in text:
        continue

    if "baca artikelnya" in text:
        continue

    # skip like
    if " likes" in text:
        continue

    if " like" in text:
        continue

    # skip view all
    if "view all" in text:
        continue

    # skip username BBC
    if text.startswith("bbcindonesia"):
        continue

    # skip waktu instagram
    if text.endswith("w"):
        continue

    if text.endswith("d"):
        continue

    if text.endswith("h"):
        continue

    # skip username (1 kata pendek)
    kata = text.split()

    if len(kata) == 1 and len(text) <= 20:
        continue

    hasil.append(text)

# =====================================
# HAPUS DUPLIKAT
# =====================================

hasil = list(dict.fromkeys(hasil))

# =====================================
# DATAFRAME BARU
# =====================================

df_bersih = pd.DataFrame(
    hasil,
    columns=["komentar"]
)

# =====================================
# SIMPAN
# =====================================

df_bersih.to_csv(
    "data/komentar_bersih.csv",
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# HASIL
# =====================================

print("\n" + "=" * 60)
print("PREPROCESSING BERHASIL")
print("=" * 60)

print(f"Jumlah komentar bersih : {len(df_bersih)}")

print("\n10 komentar pertama:\n")

print(df_bersih.head(10))

print("\nDataset berhasil disimpan di:")

print("data/komentar_bersih.csv")