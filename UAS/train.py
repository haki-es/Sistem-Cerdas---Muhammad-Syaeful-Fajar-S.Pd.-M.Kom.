from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# 1. Baca data, buang baris yang harga barunya kosong
BASE = Path(__file__).parent
df = pd.read_csv(BASE / "BIKE_DETAILS.csv").dropna(subset=["ex_showroom_price"])

# 2. Preprocessing: ubah data jadi angka
df["umur"] = 2020 - df["year"]                        # 2020 = tahun terbaru di data
df["pemilik"] = df["owner"].str[0].astype(int)        # "1st owner" -> 1
df["dealer"] = (df["seller_type"] == "Dealer").astype(int)
df["log_harga_baru"] = np.log(df["ex_showroom_price"])

FITUR = ["log_harga_baru", "umur", "km_driven", "pemilik", "dealer"]
X = df[FITUR]
y = np.log(df["selling_price"])                       # log supaya selisih harga tidak terlalu lebar

# 3. Bagi data: 80% latih, 20% uji
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Latih model
model = LinearRegression().fit(X_train, y_train)

# 5. Evaluasi di data uji, harga dikembalikan ke rupee dengan exp
asli = np.exp(y_test)
tebakan = np.exp(model.predict(X_test))
metrik = {"mae": mean_absolute_error(asli, tebakan), "r2": r2_score(asli, tebakan),
          "n": len(df), "n_latih": len(X_train), "n_uji": len(X_test)}
print(metrik)
print(dict(zip(FITUR, model.coef_.round(6))))

joblib.dump({"model": model, "fitur": FITUR, "metrik": metrik}, BASE / "model.pkl")
