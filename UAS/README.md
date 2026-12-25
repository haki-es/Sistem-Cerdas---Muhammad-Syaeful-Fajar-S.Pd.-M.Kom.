# Taksir Harga Motor Bekas

## Masalah yang diselesaikan
saayt jual atau beli motor bekas, pembeli itu bingung harga pasnya berapa. Jadi saya mencoba membuat aplikasi sederhana untuk memperkirakan harganya, yang diisi itu harga motor baru, tahun motor, sudah jalan berapa km, pemilik ke berapa, dan yang jual perorangan atau dealer.

## Dataset
Sumber: "Motorcycle Dataset" oleh Nehal Birla, dari Kaggle (https://www.kaggle.com/datasets/nehalbirla/motorcycle-dataset), file BIKE DETAILS.csv.
Lisensi: Database: Open Database (ODbL), Contents: Database Contents (DbCL)
Jumlah data: 1.061 baris, yang saya pakai 626 baris, karena sisanya kolom harga motor barunya kosong, dan harganya masih rupee India.

## Metode
Saya pakai regresi linear, soalnya masih belajar dan metode ini paling gampang saya pahami. Fiturnya ada 5: harga motor baru, umur motor (2020 dikurangi tahun motor), km, pemilik ke berapa, dan dealer atau bukan. Harganya saya ubah ke log dulu karena selisih harga antar motor jauh-jauh.

## Hasil & evaluasi
Data saya bagi 80% buat latihan (500 data) dan 20% buat tes (126 data), random_state=42.
- R² = 0,96
- MAE = sekitar ₹ 10.988 (rata-rata tebakannya meleset segini)

## Cara menjalankan
```
pip install -r requirements.txt
streamlit run app.py
```
Kalau mau melatih ulang modelnya, yang harus jalankan `python train.py`.

Link aplikasi: https://sistem-cerdas---muhammad-syaeful-fajar-spd-mkom-lpvyhsak4vzgxi.streamlit.app/

## Refleksi singkat
Yang berhasil: aplikasinya sudah bisa jalan dan bisa menghitung perkiraan harga, saya juga jadi lebih paham alurnya, mulaii dari membaca data, latih model, sampai jadi aplikasi.

Kekurangannya: datanya itu dari India, jadi belum cocok untuk harga motor di Indonesia, merek motor dan kondisi motornya juga belum dihitung.

Ke depannya: pengen mencoba pakai data motor Indonesia, terus nambahin juga merek sama cc motornya.
