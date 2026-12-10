# Optimasi Pemilihan Menu Makanan Harian Menggunakan Algoritma Genetika

Aplikasi web berbasis **Python (Streamlit)** untuk mengoptimalkan pemilihan kombinasi menu makanan harian (sarapan, makan siang, dan makan malam) berdasarkan target **kalori, protein, dan lemak** menggunakan metode **Algoritma Genetika (AG)**.

## Fitur Utama
- **Perhitungan Kebutuhan Gizi Otomatis**: Menghitung *Basal Metabolic Rate* (BMR) menggunakan persamaan **Mifflin–St Jeor** (berlaku untuk usia ≥ 6 tahun, laki-laki maupun perempuan) serta *Total Daily Energy Expenditure* (TDEE) berdasarkan faktor aktivitas fisik (`1,2` – `1,9`).
- **Proporsi Makronutrien Seimbang**: Menurunkan target protein (`15%`, $1\text{ g} = 4\text{ kkal}$) dan target lemak (`25%`, $1\text{ g} = 9\text{ kkal}$).
- **Dataset Pangan Indonesia**: Menggunakan 15 jenis pangan harian berdasarkan rujukan Tabel Komposisi Pangan Indonesia (TKPI) dan portal Panganku yang terbagi dalam kategori makanan pokok, lauk hewani/nabati, serta sayur/buah.
- **Optimasi Algoritma Genetika**:
  - Representasi 9 gen per kromosom (3 sesi makan × 3 komponen gizi).
  - *Elitism* (2 individu terbaik), *Tournament Selection* ($k = 3$), *One-Point Crossover* ($P_c = 0{,}8$), dan mutasi acak sesuai kategori gen ($P_m = 0{,}2$).
  - Fungsi *fitness* berbasis deviasi relatif terbobot ($w_K = 0{,}5$, $w_P = 0{,}3$, $w_L = 0{,}2$) serta penalti keragaman menu bila item unik $< 7$.
- **Visualisasi & Evaluasi**: Menampilkan tabel rekomendasi menu per waktu makan, tabel selisih serta persentase deviasi terhadap target, dan grafik konvergensi nilai *fitness* tiap generasi.

## Struktur File
```text
optimasi-menu-ag/
├── app.py              # Kode utama aplikasi web Streamlit & Algoritma Genetika
├── requirements.txt    # Daftar dependensi Python
└── README.md           # Dokumentasi project
