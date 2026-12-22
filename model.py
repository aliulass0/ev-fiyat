"""Temsili veri setini üretir ve Lineer Regresyon modelini eğitir."""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split

MODEL_ADI = "Lineer Regresyon (scikit-learn)"


def veri_seti_olustur(adet=600):
    # Sabit tohum (42): her çalıştırmada aynı veri, aynı sonuç
    rng = np.random.default_rng(42)
    m2 = rng.integers(30, 401, adet)
    oda = np.clip(np.round(m2 / 40) + rng.integers(-1, 2, adet), 1, 6)
    yas = rng.integers(0, 51, adet)
    # TL: m² başına ~43.000, her oda +100.000, her yaş -20.000
    fiyat = 150_000 + 43_000 * m2 + 100_000 * oda - 20_000 * yas
    fiyat = fiyat * rng.normal(1.0, 0.10, adet)  # yaklaşık %10 piyasa gürültüsü
    return np.column_stack([m2, oda, yas]), fiyat


def modeli_egit():
    X, y = veri_seti_olustur()
    # Verinin %80'i eğitim, %20'si test için
    X_egitim, X_test, y_egitim, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    model = LinearRegression().fit(X_egitim, y_egitim)
    r2 = r2_score(y_test, model.predict(X_test))
    return model, r2


def varsayilan_oda(m2):
    # Oda boş bırakılırsa alana göre tahmin et (120 m² -> 3)
    return int(min(max(round(m2 / 40), 1), 6))
