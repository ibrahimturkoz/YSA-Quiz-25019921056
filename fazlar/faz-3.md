# Faz 3: Model (20 puan)
Süre: 18-22 dk

`main.py` sonuna ekle:
```python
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
```
Çalıştır: `.venv\Scripts\python main.py` (macOS/Linux: `.venv/bin/python main.py`)

## Kontrol
- [x] Mimari yazdırıldı
- [x] Toplam parametre 109.386

## Kapanış
Kontroller geçince kutuları `[x]` yap, sonra (push için onay iste):
```
git add main.py sonuclar fazlar/faz-3.md
git commit -m "faz-3: Model (20 puan)"
git push
```
