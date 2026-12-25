# Taksir Harga Motor Bekas

## Masalah yang diselesaikan
Penjual dan pembeli motor bekas sering bingung menentukan harga wajar. Aplikasi ini memberi perkiraan harga dari harga baru, tahun, jarak tempuh, jumlah pemilik, dan tipe penjual.

## Dataset
Sumber: "Motorcycle Dataset" oleh Nehal Birla, Kaggle (https://www.kaggle.com/datasets/nehalbirla/motorcycle-dataset), file BIKE DETAILS.csv.
Lisensi: Database: Open Database (ODbL), Contents: Database Contents (DbCL).
Jumlah data: 1.061 baris; 626 baris dipakai (yang punya harga motor baru). Harga dalam rupee India.

## Metode
Regresi linear 5 fitur: log harga baru, umur (2020 - tahun), km, pemilik ke-, dealer/individu. Target: log harga jual.

## Hasil & evaluasi
Train/test split 80:20 (500 latih, 126 uji), random_state=42.
R² data uji = 0,96. MAE = sekitar ₹ 10.988.

## Cara menjalankan
pip install -r requirements.txt
python train.py   (opsional, model.pkl sudah disediakan)
streamlit run app.py

## Refleksi singkat
Berhasil: model sederhana dan mudah dijelaskan, dengan R² tinggi, terutama karena harga baru sangat menentukan harga bekas.
Keterbatasan: data pasar India sehingga tidak berlaku untuk harga di Indonesia; 435 baris dibuang karena harga baru kosong; merek dan kondisi fisik motor tidak diperhitungkan.
Rencana perbaikan: memakai data motor bekas Indonesia, menambah fitur merek dan cc, membandingkan dengan metode lain.
