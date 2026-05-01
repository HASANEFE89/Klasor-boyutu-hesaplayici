# Klasör Boyutu Hesaplayıcı:

Kullanıcıdan alınan bir klasörün toplam boyutunu ve içindeki dosya sayısını hesaplar.

# Özellikler:

 Bir klasörün toplam boyutunu hesaplar
 Tüm alt klasörleri dahil eder
 Toplam dosya sayısını gösterir
 Erişim izni olmayan dosyaları atlar

# Gereksinimler:

* Python 3

Ekstra bir kütüphane gerekmez!!!!

# Kullanım:

Programı çalıştırmak için:

python main.py

Program çalıştığında senden bir klasör yollu ister:

Enter folder path:

Geçerli bir klasör yolu girdiğinde sonuçlar ekranda gösterilir.

# Nasıl çalışır?

 Girilen yolun var olup olmadığı kontrol edilir
 Eğer geçerliyse:

  * Klasördeki tüm dosyalar taranır
  * Toplam boyut hesaplanır (byte, KB ve MB olarak)
  * Toplam dosya sayısı bulunur
 Sonuçlar ekrana yazdırılır

# Proje Yapısı:

 `main.py` → Kullanıcıdan giriş alır ve sonuçları gösterir
 `scanner.py` → Klasörü tarar, boyut ve dosya sayısını hesaplar

# önemli Notlar:

 Sadece klasörler için çalışır (dosya girersen hata verir)
 Bazı dosyalara erişim izni yoksa atlanır
 Veriler kaydedilmez, sadece anlık hesaplama yapılır

