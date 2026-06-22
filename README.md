# Analisis Kesenjangan Narasi Media Massa dan Opini Publik Menggunakan NLP

## Deskripsi

Project ini merupakan implementasi **Natural Language Processing (NLP)** untuk menganalisis kesenjangan narasi antara media massa dan opini publik mengenai pelemahan nilai tukar Rupiah.

Sumber data yang digunakan terdiri dari:

- Artikel CNBC Indonesia
- Komentar Instagram BBC Indonesia

Analisis dilakukan menggunakan model **IndoBERT Sentiment Analysis** untuk membandingkan sentimen media dengan sentimen masyarakat.

---

## Teknologi yang Digunakan

- Python
- BeautifulSoup4
- Selenium
- Pandas
- Sastrawi
- Matplotlib
- WordCloud
- HuggingFace Transformers
- IndoBERT Sentiment Analysis

---

## Struktur Project

```
PythonProject1/
│
├── data/
│   ├── artikel_cnbc.csv
│   ├── komentar_instagram.csv
│   ├── komentar_bersih.csv
│   ├── komentar_stopword.csv
│   ├── hasil_sentimen.csv
│   └── hasil_sentimen_artikel.csv
│
├── output/
│   ├── frekuensi_kata.csv
│   ├── top20_kata.png
│   ├── wordcloud.png
│   ├── grafik_sentimen.png
│   ├── grafik_sentimen_artikel.png
│   ├── grafik_perbandingan.png
│   └── perbandingan_sentimen.csv
│
├── scraping_cnbc.py
├── scraping_instagram.py
├── preprocessing.py
├── stopwords.py
├── word_frequency.py
├── sentiment_analysis.py
├── sentiment_artikel.py
├── comparison.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Cara Menjalankan

### 1. Install dependency

```bash
pip install -r requirements.txt
```

### 2. Scraping Artikel CNBC

```bash
python scraping_cnbc.py
```

### 3. Scraping Komentar Instagram

```bash
python scraping_instagram.py
```

### 4. Preprocessing

```bash
python preprocessing.py
```

### 5. Stopword Removal

```bash
python stopwords.py
```

### 6. Analisis Frekuensi Kata

```bash
python word_frequency.py
```

### 7. Analisis Sentimen Komentar Instagram

```bash
python sentiment_analysis.py
```

### 8. Analisis Sentimen Artikel CNBC

```bash
python sentiment_artikel.py
```

### 9. Perbandingan Sentimen Media dan Publik

```bash
python comparison.py
```

---

## Output Project

Project ini menghasilkan beberapa output, antara lain:

- Dataset hasil scraping artikel CNBC
- Dataset hasil scraping komentar Instagram
- Dataset preprocessing
- Dataset stopword removal
- Word Frequency
- WordCloud
- Grafik distribusi sentimen Instagram
- Grafik sentimen artikel CNBC
- Grafik perbandingan sentimen media dan publik

---

## Dataset

### Media Massa

- CNBC Indonesia

### Media Sosial

- Komentar Instagram BBC Indonesia

---

## Model NLP

Model yang digunakan:

**crypter70/IndoBERT-Sentiment-Analysis**

---

## Author

**Merryanti Edyanto & Jesica Fretty Sihombing**

Program Studi Sistem Informasi

Universitas Atma Jaya Yogyakarta

2026