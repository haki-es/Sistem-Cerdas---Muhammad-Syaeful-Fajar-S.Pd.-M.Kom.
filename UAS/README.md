# Taksir Harga Motor Bekas

## Masalah yang diselesaikan
Kalau mau jual atau beli motor bekas, kadang kita bingung harga pasnya berapa. Jadi saya coba bikin aplikasi sederhana buat memperkirakan harganya. Yang diisi itu harga motor baru, tahun motor, sudah jalan berapa km, pemilik ke berapa, dan yang jual perorangan atau dealer.

## Dataset
Sumber: "Motorcycle Dataset" oleh Nehal Birla di Kaggle (https://www.kaggle.com/datasets/nehalbirla/motorcycle-dataset), file BIKE DETAILS.csv.
Lisensi: Database: Open Database (ODbL), Contents: Database Contents (DbCL).
Jumlah data: 1.061 baris, tapi yang dipakai 626 baris karena sisanya tidak punya harga motor baru. Data aslinya rupee India, di aplikasi saya ubah ke rupiah pakai kurs 1 rupee = Rp198 (25 Desember 2026).

## Metode
Saya pakai regresi linear, soalnya masih belajar dan metode ini paling gampang saya pahami. Fiturnya ada 5: harga motor baru, umur motor (2020 dikurangi tahun motor), km, pemilik ke berapa, dan dealer atau bukan. Harganya saya ubah ke log dulu karena selisih harga antar motor jauh-jauh.

## Hasil & evaluasi
Data saya bagi 80% buat latihan (500 data) dan 20% buat tes (126 data), random_state=42.
- R² = 0,96
- MAE = sekitar ₹ 10.988 atau kira-kira Rp 2,2 juta (rata-rata tebakannya meleset segini)

## Cara menjalankan
```
pip install -r requirements.txt
python train.py
streamlit run app.py
```
Langkah `python train.py` boleh dilewati karena `model.pkl` sudah ada.

Versi online: https://sistem-cerdas---muhammad-syaeful-fajar-spd-mkom-lpvyhsak4vzgxi.streamlit.app/

## Refleksi singkat
Yang berhasil: aplikasinya sudah bisa jalan dan bisa menghitung perkiraan harga. Saya juga jadi lebih paham alurnya, dari baca data, latih model, sampai jadi aplikasi.

Kekurangannya: datanya dari India. Walaupun sudah diubah ke rupiah, harganya belum tentu sama dengan harga motor di Indonesia. Merek motor dan kondisi motornya juga belum dihitung.

Ke depannya: pengen coba pakai data motor Indonesia, terus nambah merek sama cc motornya.
