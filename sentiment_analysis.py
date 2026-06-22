import os
import pandas as pd
import matplotlib.pyplot as plt

from transformers import pipeline

# =====================================
# MEMBUAT FOLDER OUTPUT
# =====================================

os.makedirs("output", exist_ok=True)

# =====================================
# MEMBACA DATASET
# =====================================

print("=" * 60)
print("MEMBACA DATASET")
print("=" * 60)

df = pd.read_csv("data/komentar_stopword.csv")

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

hasil_sentimen = []

total = len(df)

for i, komentar in enumerate(df["komentar"]):

    komentar = str(komentar)

    hasil = classifier(komentar)[0]

    label = hasil["label"]

    score = hasil["score"]

    hasil_sentimen.append([
        komentar,
        label,
        round(score, 4)
    ])

    print(
        f"{i+1}/{total} | {label} | {score:.4f}"
    )

# =====================================
# DATAFRAME HASIL
# =====================================

hasil_df = pd.DataFrame(
    hasil_sentimen,
    columns=[
        "komentar",
        "sentimen",
        "confidence"
    ]
)

# =====================================
# SIMPAN CSV
# =====================================

hasil_df.to_csv(
    "data/hasil_sentimen.csv",
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# HITUNG DISTRIBUSI SENTIMEN
# =====================================

jumlah = hasil_df["sentimen"].value_counts()

print("\nDistribusi Sentimen:\n")

print(jumlah)

# =====================================
# GRAFIK
# =====================================

plt.figure(figsize=(6,5))

jumlah.plot(kind="bar")

plt.title("Distribusi Sentimen Komentar Instagram")

plt.xlabel("Sentimen")

plt.ylabel("Jumlah Komentar")

plt.tight_layout()

plt.savefig(
    "output/grafik_sentimen.png",
    dpi=300
)

plt.close()

# =====================================
# SELESAI
# =====================================

print("\n" + "=" * 60)

print("ANALISIS SENTIMEN BERHASIL")

print("=" * 60)

print("\nFile yang dihasilkan:")

print("data/hasil_sentimen.csv")

print("output/grafik_sentimen.png")