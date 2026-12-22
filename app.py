"""Flask web uygulaması."""
import math
import os

from flask import Flask, render_template, request

from model import MODEL_ADI, modeli_egit, varsayilan_oda

app = Flask(__name__)

# Model, uygulama açılırken bir kez eğitilir ve bellekte tutulur
model, r2 = modeli_egit()

VARSAYILAN_YAS = 10


def sayi_oku(metin, ad, en_az, en_cok, tam_sayi=False):
    """Metni sayıya çevirir; hatalıysa Türkçe mesajla ValueError verir."""
    try:
        deger = float(metin.replace(",", "."))  # "95,5" de kabul edilir
    except ValueError:
        raise ValueError(f"{ad} için yalnızca rakam girin.")
    if not math.isfinite(deger) or not en_az <= deger <= en_cok:
        raise ValueError(f"{ad} {en_az} ile {en_cok} arasında olmalı.")
    if tam_sayi and not deger.is_integer():
        raise ValueError(f"{ad} tam sayı olmalı.")
    return deger


@app.route("/", methods=["GET", "POST"])
def ana_sayfa():
    form = {"m2": "", "oda": "", "yas": ""}
    sonuc = hata = None

    if request.method == "POST":
        form = {k: request.form.get(k, "").strip() for k in form}
        try:
            if not form["m2"]:
                raise ValueError("Lütfen evin alanını (m²) yazın.")
            m2 = sayi_oku(form["m2"], "Alan", 30, 400)
            oda = (sayi_oku(form["oda"], "Oda sayısı", 1, 8, True)
                   if form["oda"] else varsayilan_oda(m2))
            yas = (sayi_oku(form["yas"], "Bina yaşı", 0, 50, True)
                   if form["yas"] else VARSAYILAN_YAS)

            tahmin = float(model.predict([[m2, oda, yas]])[0])
            tahmin = round(tahmin / 1000) * 1000  # bin TL'ye yuvarla
            sonuc = {
                "fiyat": f"{tahmin:,.0f}".replace(",", "."),  # 4.500.000
                "m2": f"{m2:g}".replace(".", ","),
                "oda": int(oda),
                "yas": int(yas),
            }
        except ValueError as e:
            hata = str(e)

    return render_template(
        "index.html", form=form, sonuc=sonuc, hata=hata,
        model_adi=MODEL_ADI, r2=f"{r2:.2f}".replace(".", ","),
    )


if __name__ == "__main__":
    # Docker dışında denemek için; konteynerde gunicorn çalışır
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
