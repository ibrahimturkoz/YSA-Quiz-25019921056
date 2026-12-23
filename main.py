import io
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf

sys.stdout.reconfigure(encoding="utf-8")
tf.keras.utils.set_random_seed(42)

CIKTI = Path("sonuclar")
CIKTI.mkdir(exist_ok=True)
rapor = []


def yaz(metin):
    print(metin)
    rapor.append(str(metin))


def goruntu_kaydet(goruntuler, basliklar, dosya):
    fig, eksenler = plt.subplots(1, 5, figsize=(12, 3))
    for eksen, goruntu, baslik in zip(eksenler, goruntuler, basliklar):
        eksen.imshow(goruntu, cmap="gray")
        eksen.set_title(baslik)
        eksen.axis("off")
    fig.tight_layout()
    fig.savefig(CIKTI / dosya, dpi=150)
    plt.close(fig)


# AŞAMA 1: Veri seti
(x_egitim, y_egitim), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
yaz(f"Eğitim verisi: {x_egitim.shape}, etiketler: {y_egitim.shape}")
yaz(f"Test verisi: {x_test.shape}, etiketler: {y_test.shape}")
goruntu_kaydet(x_egitim[:5], [f"Etiket: {e}" for e in y_egitim[:5]],
               "ornek_goruntuler.png")

# Normalizasyon: 0-255 aralığı 0-1 aralığına çekilir
x_egitim = x_egitim.astype("float32") / 255.0
x_test = x_test.astype("float32") / 255.0

# AŞAMA 2: Model
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(28, 28)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(10, activation="softmax"),
])
tampon = io.StringIO()
model.summary(print_fn=lambda satir, **_: tampon.write(satir + "\n"))
yaz(tampon.getvalue())

# AŞAMA 3: Eğitim
model.compile(optimizer="adam",
              loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])
gecmis = model.fit(x_egitim, y_egitim, epochs=5, batch_size=64, verbose=2)
for i, (kayip, dogruluk) in enumerate(
        zip(gecmis.history["loss"], gecmis.history["accuracy"]), 1):
    yaz(f"Epoch {i}: kayıp={kayip:.4f}, doğruluk={dogruluk:.4f}")

# AŞAMA 4: Test ve görselleştirme
test_kaybi, test_dogrulugu = model.evaluate(x_test, y_test, verbose=0)
yaz(f"Test kaybı: {test_kaybi:.4f}")
yaz(f"Test doğruluğu: %{test_dogrulugu * 100:.2f}")

for anahtar, ad, dosya in [
    ("accuracy", "Eğitim Doğruluğu", "dogruluk_grafigi.png"),
    ("loss", "Eğitim Kaybı", "kayip_grafigi.png"),
]:
    plt.figure(figsize=(6, 4))
    plt.plot(range(1, 6), gecmis.history[anahtar], marker="o")
    plt.title(ad)
    plt.xlabel("Epoch")
    plt.ylabel(ad)
    plt.xticks(range(1, 6))
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(CIKTI / dosya, dpi=150)
    plt.close()

secilen = np.random.default_rng(42).choice(len(x_test), 5, replace=False)
olasiliklar = model.predict(x_test[secilen], verbose=0)
tahminler = olasiliklar.argmax(axis=1)
for i, t, p in zip(secilen, tahminler, olasiliklar):
    yaz(f"Test #{i}: gerçek={y_test[i]}, tahmin={t}, olasılık=%{p[t] * 100:.1f}")
goruntu_kaydet(x_test[secilen],
               [f"Gerçek: {y_test[i]} / Tahmin: {t}"
                for i, t in zip(secilen, tahminler)],
               "tahminler.png")

(CIKTI / "sonuclar.txt").write_text("\n".join(rapor), encoding="utf-8")



