# Faz 4: Eğitim (15 puan)
Süre: 22-27 dk

`main.py` sonuna ekle:
```python
# AŞAMA 3: Eğitim
model.compile(optimizer="adam",
              loss="sparse_categorical_crossentropy",
              metrics=["accuracy"])
gecmis = model.fit(x_egitim, y_egitim, epochs=5, batch_size=64, verbose=2)
for i, (kayip, dogruluk) in enumerate(
        zip(gecmis.history["loss"], gecmis.history["accuracy"]), 1):
    yaz(f"Epoch {i}: kayıp={kayip:.4f}, doğruluk={dogruluk:.4f}")
```
Çalıştır: `.venv\Scripts\python main.py` (macOS/Linux: `.venv/bin/python main.py`)

## Kontrol
- [x] 5 epoch tamamlandı
- [x] Her epoch 938 iterasyon

## Kapanış
Kontroller geçince kutuları `[x]` yap, sonra (push için onay iste):
```
git add main.py sonuclar fazlar/faz-4.md
git commit -m "faz-4: Eğitim (15 puan)"
git push
```
