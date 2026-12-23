# Yapay Sinir Ağı ile El Yazısı Rakam Tanıma

![Python](https://img.shields.io/badge/Python-3.12.10-3776AB?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.22.1-FF6F00?logo=tensorflow&logoColor=white)
![Veri Seti](https://img.shields.io/badge/Veri_Seti-MNIST-0A66C2)
![Test Doğruluğu](https://img.shields.io/badge/Test_Do%C4%9Frulu%C4%9Fu-%2597.57-2EA043)

> TensorFlow ve Keras kullanılarak geliştirilen, MNIST veri setindeki 0-9 arası el yazısı rakamları **%97.57** doğrulukla sınıflandıran çok katmanlı yapay sinir ağı (MLP) projesi. Eğitim süreci ve model tahminleri otomatik olarak kaydedilip grafiklerle görselleştirilmektedir.

- **Öğrenci:** İbrahim Türköz
- **Öğrenci No:** 25019921056

---

## İçindekiler
- [Amaç](#amaç)
- [Veri Seti](#veri-seti)
- [Teknolojiler](#teknolojiler)
- [Çalıştırma](#çalıştırma)
- [Model Mimarisi](#model-mimarisi)
- [Eğitim Parametreleri](#eğitim-parametreleri)
- [Sonuçlar](#sonuçlar)
- [Sorular ve Cevaplar](#sorular-ve-cevaplar)
- [Proje Yapısı](#proje-yapısı)
- [Lisans ve Not](#lisans-ve-not)

---

## Amaç
MNIST veri seti üzerinde eğitilen çok katmanlı bir yapay sinir ağı (YSA) aracılığıyla, 0 ile 9 arasındaki el yazısı rakam görüntülerini yüksek doğrulukla tanımak ve sınıflandırmak.

## Veri Seti
Çalışmada derin öğrenme literatürünün standart referans veri setlerinden **MNIST** kullanılmıştır:
- **Görüntü Boyutu:** `28x28` piksel, tek kanallı (gri tonlamalı)
- **Eğitim Seti:** `60.000` örnek
- **Test Seti:** `10.000` örnek
- **Ön İşleme:** `0-255` aralığındaki piksel değerleri `[0, 1]` aralığına normalize edilmiştir.

## Teknolojiler
- **Python (`3.12.10`):** Temel programlama dili
- **TensorFlow / Keras (`2.22.1`):** Yapay sinir ağı modelinin kurulması ve eğitilmesi
- **NumPy:** Matris işlemleri ve sayısal hesaplamalar
- **Matplotlib:** Örnek görüntülerin, eğitim grafiklerinin ve tahmin çıktılarının görselleştirilmesi

## Çalıştırma
Gerekli bağımlılıkları yükleyip modeli eğitmek ve sonuçları üretmek için proje dizininde aşağıdaki komutları çalıştırın:

```bash
# 1. Gerekli kütüphaneleri yükleyin
pip install -r requirements.txt

# 2. Eğitim, değerlendirme ve görselleştirme sürecini başlatın
python main.py
```

Çalıştırma tamamlandığında tüm metrikler ve görseller otomatik olarak `sonuclar/` klasörüne kaydedilir.

## Model Mimarisi

| Katman | Çıkış | Aktivasyon | Parametre |
|---|---|---|---|
| Girdi + Flatten | 784 | - | 0 |
| Dense 1 | 128 | ReLU | 100.480 |
| Dense 2 | 64 | ReLU | 8.256 |
| Çıkış | 10 | Softmax | 650 |
| **Toplam** | | | **109.386** |

### Neden Bu Mimari?
`28x28` boyutundaki görüntüler **Flatten** katmanıyla `784` elemanlı tek boyutlu vektöre dönüştürülür. Ardından gelen `128` ve `64` nöronlu iki tam bağlantılı (**Dense**) gizli katman, piksel örüntülerinden kademeli olarak daha soyut öznitelikler çıkarır; **ReLU** aktivasyonu ise doğrusal olmayan ilişkileri öğrenirken kaybolan gradyan (vanishing gradient) sorununu önler. Toplam **109.386** parametreli bu yapı, aşırı öğrenme (overfitting) riskini ve hesaplama maliyetini düşük tutarken yüksek sınıflandırma başarısı sunar.

## Eğitim Parametreleri
- **Optimizer:** Adam
- **Epoch Sayısı:** 5
- **Batch Size:** 64
- **Kayıp Fonksiyonu (Loss):** Sparse Categorical Crossentropy
- **Değerlendirme Metriği:** Accuracy (Doğruluk)

## Sonuçlar
5 epoch süren eğitim sonunda modelin `10.000` örneklik test veri seti üzerindeki performansı:

- **Test doğruluğu:** `%97.57`
- **Test kaybı:** `0.0791`

Tüm ham eğitim ve test çıktılarına [sonuclar.txt](sonuclar/sonuclar.txt) dosyasından ulaşabilirsiniz.

### Veri Setinden Örnek Görüntüler

![Örnek Görüntüler](sonuclar/ornek_goruntuler.png)

### Eğitim Süreci Doğruluk Grafiği

![Doğruluk Grafiği](sonuclar/dogruluk_grafigi.png)

### Eğitim Süreci Kayıp Grafiği

![Kayıp Grafiği](sonuclar/kayip_grafigi.png)

### Test Seti Üzerinde Örnek Tahminler

![Tahminler](sonuclar/tahminler.png)

## Sorular ve Cevaplar

**1. Görüntüleri neden normalize ettiniz?**  
Piksel değerleri ham halde `0-255` arasındadır. Bu değerleri `0-1` aralığına çekmek, gradyanların daha dengeli hesaplanmasını ve eğitim sürecinin hem daha hızlı hem de daha kararlı ilerlemesini sağlar.

**2. Çıkış katmanında neden 10 nöron kullandınız?**  
Veri setinde `0`'dan `9`'a kadar toplam `10` farklı rakam sınıfı vardır. Çıkış katmanındaki her bir nöron, ilgili rakam sınıfına ait olasılık değerini verir.

**3. Softmax aktivasyon fonksiyonunun görevi nedir?**  
Çıkış katmanındaki ham değerleri toplamı `1` olan olasılıklara dönüştürür. En yüksek olasılık değerine sahip sınıf, modelin nihai tahminidir.

**4. İterasyon sayısı**  
`60.000 / 64 = 937,5` hesabında son eksik batch (`32` örnek) de işlendiği için bir epoch `938` iterasyondan oluşur. `5` epoch sonunda toplam iterasyon sayısı: `938 x 5 = 4.690` iterasyondur.

**5. Başarı oranı ve iyileştirme**  
Modelin test doğruluğu `%97.57` olmuştur. Performansı daha da artırmak için evrişimli sinir ağı (CNN) kullanılabilir, veri artırma (küçük döndürme ve kaydırma işlemleri) uygulanabilir, Dropout katmanı eklenebilir, epoch sayısı erken durdurma (Early Stopping) ile ayarlanabilir ve öğrenme oranı ile nöron sayıları ayrı bir doğrulama setiyle denenebilir.

## Proje Yapısı

```text
quiz/
├── fazlar/                  # Proje uygulama adımları ve faz yönergeleri
├── sonuclar/                # Eğitim çıktıları ve görselleştirmeler
│   ├── dogruluk_grafigi.png
│   ├── kayip_grafigi.png
│   ├── ornek_goruntuler.png
│   ├── sonuclar.txt
│   └── tahminler.png
├── main.py                  # Veri hazırlama, model kurma, eğitim ve test kodu
├── requirements.txt         # Gerekli Python kütüphaneleri
└── README.md                # Proje dokümantasyonu
```

## Lisans ve Not
Bu proje akademik eğitim ve değerlendirme kapsamında geliştirilmiştir; eğitim amaçlı inceleme ve kullanıma açıktır.
