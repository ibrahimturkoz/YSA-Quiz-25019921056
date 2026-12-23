# Faz 2: Veri seti (15 puan)
Süre: 12-18 dk

`main.py` dosyasını şu kodla oluştur:
```python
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
```
Çalıştır: `.venv\Scripts\python main.py` (macOS/Linux: `.venv/bin/python main.py`)

## Kontrol
- [ ] Boyutlar (60000, 28, 28) ve (10000, 28, 28)
- [ ] `sonuclar/ornek_goruntuler.png` 5 etiketli görüntü içeriyor

## Kapanış
Kontroller geçince kutuları `[x]` yap, sonra (push için onay iste):
```
git add main.py sonuclar fazlar/faz-2.md
git commit -m "faz-2: Veri seti (15 puan)"
git push
```
