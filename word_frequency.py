import os
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud

# =====================================
# MEMBUAT FOLDER OUTPUT
# =====================================

os.makedirs("output", exist_ok=True)

# =====================================
# MEMBACA DATASET
# =====================================

print("=" * 60)
print("MEMBACA DATASET STOPWORD")
print("=" * 60)

df = pd.read_csv("data/komentar_stopword.csv")

# =====================================
# KUMPULKAN SEMUA TEKS
# =====================================

text = " ".join(df["komentar"].astype(str))

# =====================================
# TOKENISASI
# =====================================

kata = text.split()

# =====================================
# KATA YANG TIDAK INGIN DIHITUNG
# =====================================

custom_stopword = {
    "yg",
    "ga",
    "gak",
    "aja",
    "pak",
    "lah",
    "kok",
    "sbg",
    "krn",
    "udah",
    "uda",
    "nya",
    "nih",
    "dong",
    "aja",
    "sm",
    "d",
    "x",
    "k",
    "wong",
    "ya",
    "itu",
    "ini"
}

kata_bersih = [
    k for k in kata
    if k not in custom_stopword and len(k) > 2
]

# =====================================
# HITUNG FREKUENSI
# =====================================

counter = Counter(kata_bersih)

top20 = counter.most_common(20)

df_freq = pd.DataFrame(
    top20,
    columns=["kata", "frekuensi"]
)

# =====================================
# SIMPAN CSV
# =====================================

df_freq.to_csv(
    "output/frekuensi_kata.csv",
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# CETAK HASIL
# =====================================

print("\nTOP 20 KATA\n")

print(df_freq)

# =====================================
# BAR CHART
# =====================================

plt.figure(figsize=(12,6))

plt.bar(
    df_freq["kata"],
    df_freq["frekuensi"]
)

plt.title("Top 20 Kata yang Paling Sering Muncul")

plt.xlabel("Kata")

plt.ylabel("Frekuensi")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "output/top20_kata.png",
    dpi=300
)

plt.close()

# =====================================
# WORDCLOUD
# =====================================

wordcloud = WordCloud(
    width=1200,
    height=600,
    background_color="white"
).generate(" ".join(kata_bersih))

plt.figure(figsize=(12,6))

plt.imshow(wordcloud)

plt.axis("off")

plt.tight_layout()

plt.savefig(
    "output/wordcloud.png",
    dpi=300
)

plt.close()

# =====================================
# SELESAI
# =====================================

print("\n" + "="*60)

print("WORD FREQUENCY BERHASIL")

print("="*60)

print("\nFile yang dihasilkan:")

print("output/frekuensi_kata.csv")

print("output/top20_kata.png")

print("output/wordcloud.png")