# ReaksiKu – Organic Reaction Explorer

Aplikasi pembelajaran kimia organik berbasis Streamlit untuk Kelompok 7.

## Fitur
- Eksplorasi reaksi berdasarkan kategori, senyawa awal, dan pereaksi.
- Prediksi produk, persamaan reaksi, serta pembahasan mekanisme.
- Materi lengkap substitusi, adisi, redoks, dan eliminasi.
- Tabel perbandingan, kuis dengan pembahasan, glosarium, dan riwayat eksplorasi.
- Tampilan dengan kontras warna yang ditingkatkan agar teks dan pilihan lebih mudah dibaca.

## Menjalankan secara lokal
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy ke Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, `README.md`, dan folder `.streamlit` ke repository GitHub.
2. Hubungkan repository ke Streamlit Community Cloud.
3. Pilih `app.py` sebagai **Main file path**, lalu deploy.

## Struktur repository
```text
ReaksiKu/
├── app.py
├── requirements.txt
├── README.md
└── .streamlit/
    └── config.toml
```

Materi dan prediksi produk merupakan contoh edukatif. Hasil reaksi sebenarnya dapat dipengaruhi struktur molekul, pereaksi, pelarut, katalis, suhu, dan kondisi lainnya.
