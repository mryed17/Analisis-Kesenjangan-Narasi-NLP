import os
import pandas as pd
import matplotlib.pyplot as plt

from transformers import pipeline

# =====================================
# MEMBUAT FOLDER OUTPUT
# =====================================

os.makedirs("output", exist_ok=True)

# =====================================
# MEMBACA DATASET ARTIKEL
# =====================================

print("=" * 60)
print("MEMBACA DATASET ARTIKEL CNBC")
print("=" * 60)

df = pd.read_csv("data/artikel_cnbc.csv")

print(df.head())

# =====================================
# LOAD MODEL INDOBERT
# =====================================

print("\nLoading IndoBERT...")

classifier = pipeline(
    "sentiment-analysis",
    model="crypter70/IndoBERT-Sentiment-Analysis",
    tokenizer="crypter70/IndoBERT-Sentiment-Analysis"
)

print("Model berhasil dimuat.\n")

# =====================================
# ANALISIS SENTIMEN
# =====================================

hasil = []

total = len(df)

for i, row in df.iterrows():

    judul = str(row["judul"])
    tanggal = str(row["tanggal"])
    sumber = str(row["sumber"])
    isi = str(row["isi_artikel"])

    # Artikel cukup panjang, batasi agar aman untuk model
    isi = isi[:512]

    prediksi = classifier(isi)[0]

    label = prediksi["label"]
    score = round(prediksi["score"], 4)

    hasil.append([
        judul,
        tanggal,
        sumber,
        label,
        score
    ])

    print(f"{i+1}/{total}")
    print("Judul     :", judul)
    print("Sentimen  :", label)
    print("Confidence:", score)
    print("-"*50)

# =====================================
# DATAFRAME HASIL
# =====================================

hasil_df = pd.DataFrame(
    hasil,
    columns=[
        "judul",
        "tanggal",
        "sumber",
        "sentimen",
        "confidence"
    ]
)

# =====================================
# SIMPAN CSV
# =====================================

hasil_df.to_csv(
    "data/hasil_sentimen_artikel.csv",
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# GRAFIK
# =====================================

jumlah = hasil_df["sentimen"].value_counts()

plt.figure(figsize=(6,5))

jumlah.plot(kind="bar")

plt.title("Sentimen Artikel CNBC")

plt.xlabel("Sentimen")

plt.ylabel("Jumlah Artikel")

plt.tight_layout()

plt.savefig(
    "output/grafik_sentimen_artikel.png",
    dpi=300
)

plt.close()

# =====================================
# HASIL
# =====================================

print("\n")
print("=" * 60)
print("HASIL ANALISIS SENTIMEN ARTIKEL")
print("=" * 60)

print(hasil_df)

print("\nDistribusi Sentimen:")
print(jumlah)

print("\nFile berhasil dibuat:")

print("data/hasil_sentimen_artikel.csv")
print("output/grafik_sentimen_artikel.png")