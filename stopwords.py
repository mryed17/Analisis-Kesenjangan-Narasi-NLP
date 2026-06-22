import pandas as pd
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory

# =====================================
# MEMBACA DATASET
# =====================================

print("=" * 60)
print("MEMBACA DATASET HASIL PREPROCESSING")
print("=" * 60)

df = pd.read_csv("data/komentar_bersih.csv")

# =====================================
# MEMBUAT STOPWORD REMOVER
# =====================================

factory = StopWordRemoverFactory()
stopword = factory.create_stop_word_remover()

# =====================================
# HAPUS STOPWORD
# =====================================

hasil = []

for komentar in df["komentar"]:

    komentar = str(komentar)

    komentar_bersih = stopword.remove(komentar)

    komentar_bersih = " ".join(komentar_bersih.split())

    hasil.append(komentar_bersih)

# =====================================
# DATAFRAME BARU
# =====================================

df_stopword = pd.DataFrame({
    "komentar": hasil
})

# =====================================
# SIMPAN
# =====================================

df_stopword.to_csv(
    "data/komentar_stopword.csv",
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# HASIL
# =====================================

print("\n" + "=" * 60)
print("STOPWORD REMOVAL BERHASIL")
print("=" * 60)

print("Jumlah data :", len(df_stopword))

print("\n10 komentar pertama:\n")

print(df_stopword.head(10))

print("\nDataset berhasil disimpan di:")

print("data/komentar_stopword.csv")