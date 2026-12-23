# Faz 6: README ve yorumlar (20 puan)
Süre: 35-48 dk

`README.md` dosyasını aşağıdaki şablonla oluştur. `<...>` alanlarını `AGENTS.md` ve `sonuclar/sonuclar.txt` ile doldur.
Kullanıcıdan 5 cevabı kendi cümleleriyle gözden geçirmesini iste.

~~~markdown
# Yapay Sinir Ağı ile El Yazısı Rakam Tanıma

**Öğrenci:** <AD_SOYAD>
**Öğrenci No:** <OGRENCI_NO>

## Amaç
MNIST veri setiyle eğitilen bir yapay sinir ağının 0-9 arası el yazısı rakamları tanıması.

## Veri Seti
MNIST: 28x28 gri tonlamalı görüntüler, 60.000 eğitim ve 10.000 test örneği.

## Teknolojiler
Python, TensorFlow/Keras, NumPy, Matplotlib

## Çalıştırma
    pip install -r requirements.txt
    python main.py

## Model Mimarisi
| Katman | Çıkış | Aktivasyon | Parametre |
|---|---|---|---|
| Girdi + Flatten | 784 | - | 0 |
| Dense 1 | 128 | ReLU | 100.480 |
| Dense 2 | 64 | ReLU | 8.256 |
| Çıkış | 10 | Softmax | 650 |
| **Toplam** | | | **109.386** |

## Eğitim Parametreleri
Optimizer: Adam, Epoch: 5, Batch size: 64,
Kayıp: Sparse Categorical Crossentropy, Metrik: Accuracy

## Sonuçlar
- Test doğruluğu: <TEST_DOGRULUGU>
- Test kaybı: <TEST_KAYBI>

Tüm çıktılar: [sonuclar.txt](sonuclar/sonuclar.txt)

![Örnekler](sonuclar/ornek_goruntuler.png)
![Doğruluk](sonuclar/dogruluk_grafigi.png)
![Kayıp](sonuclar/kayip_grafigi.png)
![Tahminler](sonuclar/tahminler.png)

## Sorular ve Cevaplar

**1. Görüntüleri neden normalize ettiniz?**
Piksel değerleri 0-255 arasındadır. Bunları 0-1 aralığına çekmek gradyanların
daha dengeli olmasını, eğitimin daha hızlı ve kararlı ilerlemesini sağlar.

**2. Çıkış katmanında neden 10 nöron kullandınız?**
0'dan 9'a kadar 10 sınıf vardır. Her nöron bir rakamın olasılığını verir.

**3. Softmax aktivasyon fonksiyonunun görevi nedir?**
Çıkış değerlerini toplamı 1 olan olasılıklara dönüştürür.
En yüksek olasılıklı sınıf modelin tahminidir.

**4. İterasyon sayısı**
60.000 / 64 = 937,5. Son eksik batch (32 örnek) da işlendiği için
bir epoch 938 iterasyondur. Toplam: 938 x 5 = 4.690 iterasyon.

**5. Başarı oranı ve iyileştirme**
Modelin test doğruluğu <TEST_DOGRULUGU> oldu. Performansı artırmak için CNN
kullanılabilir, veri artırma (küçük döndürme ve kaydırma) yapılabilir,
Dropout eklenebilir, epoch sayısı erken durdurma ile ayarlanabilir ve
öğrenme oranı ile nöron sayıları ayrı bir doğrulama setiyle denenebilir.
~~~

## Kontrol
- [ ] README içinde `<...>` kalmadı
- [ ] Sayılar `sonuclar.txt` ile aynı
- [ ] Cevaplar öğrenci tarafından gözden geçirildi

## Kapanış
Kontroller geçince kutuları `[x]` yap, sonra (push için onay iste):
```
git add README.md fazlar/faz-6.md
git commit -m "faz-6: README ve yorumlar (20 puan)"
git push
```
