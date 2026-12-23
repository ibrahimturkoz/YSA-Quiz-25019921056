# Faz 5: Test ve görselleştirme (20 puan)
Süre: 27-35 dk

`main.py` sonuna ekle:
```python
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
```
Çalıştır: `.venv\Scripts\python main.py` (macOS/Linux: `.venv/bin/python main.py`)

## Kontrol
- [x] Test kaybı ve doğruluğu yazdırıldı
- [x] `sonuclar/` içinde 4 PNG ve `sonuclar.txt` var
- [x] Test doğruluğu %95 altındaysa kod kontrol edildi

## Kapanış
Kontroller geçince kutuları `[x]` yap, sonra (push için onay iste):
```
git add main.py sonuclar fazlar/faz-5.md
git commit -m "faz-5: Test ve görselleştirme (20 puan)"
git push
```
