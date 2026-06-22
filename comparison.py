import os
import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# MEMBUAT FOLDER OUTPUT
# =====================================

os.makedirs("output", exist_ok=True)

# =====================================
# MEMBACA DATASET
# =====================================

print("=" * 60)
print("MEMBACA HASIL SENTIMEN")
print("=" * 60)

instagram = pd.read_csv("data/hasil_sentimen.csv")
artikel = pd.read_csv("data/hasil_sentimen_artikel.csv")

# =====================================
# HITUNG SENTIMEN INSTAGRAM
# =====================================

ig_count = instagram["sentimen"].value_counts()

# Pastikan semua label ada
for label in ["POSITIVE", "NEUTRAL", "NEGATIVE"]:
    if label not in ig_count:
        ig_count[label] = 0

ig_count = ig_count[["POSITIVE", "NEUTRAL", "NEGATIVE"]]

# =====================================
# HITUNG SENTIMEN ARTIKEL
# =====================================

artikel_count = artikel["sentimen"].value_counts()

for label in ["POSITIVE", "NEUTRAL", "NEGATIVE"]:
    if label not in artikel_count:
        artikel_count[label] = 0

artikel_count = artikel_count[["POSITIVE", "NEUTRAL", "NEGATIVE"]]

# =====================================
# MEMBUAT TABEL PERBANDINGAN
# =====================================

perbandingan = pd.DataFrame({

    "Sentimen": ["POSITIVE", "NEUTRAL", "NEGATIVE"],

    "Instagram": ig_count.values,

    "Artikel CNBC": artikel_count.values

})

# =====================================
# SIMPAN CSV
# =====================================

perbandingan.to_csv(

    "output/perbandingan_sentimen.csv",

    index=False,

    encoding="utf-8-sig"

)

# =====================================
# CETAK HASIL
# =====================================

print("\nTABEL PERBANDINGAN\n")

print(perbandingan)

# =====================================
# GRAFIK
# =====================================

plt.figure(figsize=(8,6))

x = range(len(perbandingan))

width = 0.35

plt.bar(

    [i - width/2 for i in x],

    perbandingan["Instagram"],

    width,

    label="Instagram"

)

plt.bar(

    [i + width/2 for i in x],

    perbandingan["Artikel CNBC"],

    width,

    label="Artikel CNBC"

)

plt.xticks(

    x,

    perbandingan["Sentimen"]

)

plt.xlabel("Sentimen")

plt.ylabel("Jumlah")

plt.title("Perbandingan Sentimen Media vs Publik")

plt.legend()

plt.tight_layout()

plt.savefig(

    "output/grafik_perbandingan.png",

    dpi=300

)

plt.close()

# =====================================
# INSIGHT SEDERHANA
# =====================================

dominan_ig = instagram["sentimen"].value_counts().idxmax()
dominan_artikel = artikel["sentimen"].value_counts().idxmax()

print("\n" + "="*60)

print("RINGKASAN")

print("="*60)

print(f"Sentimen dominan Instagram : {dominan_ig}")

print(f"Sentimen dominan Artikel   : {dominan_artikel}")

if dominan_ig != dominan_artikel:

    print("\nKESIMPULAN:")

    print("Terdapat perbedaan narasi antara media dan opini publik.")

else:

    print("\nKESIMPULAN:")

    print("Narasi media dan opini publik cenderung selaras.")

print("\nFile berhasil dibuat:")

print("output/perbandingan_sentimen.csv")

print("output/grafik_perbandingan.png")