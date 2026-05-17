# 🎓 Online Kurs Platformu

Bu proje, bir online eğitim platformunun temel işlevlerini (Eğitmen, Kurs, Öğrenci ve Kayıt yönetimi) yönetmek için geliştirilmiş, Nesne Yönelimli Programlama (OOP) prensiplerine dayalı bir masaüstü uygulamasıdır.

## 🚀 Özellikler

*   **👨‍🏫 Eğitmen Yönetimi:** Yeni eğitmen ekleme ve mevcut eğitmenleri silme (aktif kursu olmayanlar).
*   **📚 Kurs Yönetimi:** Eğitmen atayarak ve kontenjan belirleyerek yeni kurslar oluşturma.
*   **👤 Öğrenci İşlemleri:** E-posta doğrulaması ile öğrenci kaydı ve öğrenci silme (kontenjan iadesi ile).
*   **✅ Kayıt İşlemleri:** Öğrencileri mevcut kurslara kaydetme, mükerrer kayıt ve kontenjan kontrolü.
*   **📊 Özet Rapor:** Platformdaki toplam sayıları ve kurs doluluk oranlarını gösteren görsel raporlama.

## 🛠️ Teknolojiler

*   **Dil:** Python 3.x
*   **Arayüz:** CustomTkinter (Modern GUI bileşenleri için)
*   **Mantık Katmanı:** OOP (Encapsulation, Composition, Inheritance simülasyonu)

## 📦 Kurulum

1.  Projeyi bilgisayarınıza indirin.
2.  Gerekli kütüphaneyi yüklemek için terminale şu komutu yazın:
    ```bash
    pip install customtkinter
    ```

## 🖥️ Kullanım

Uygulamayı başlatmak için ana dizinde şu komutu çalıştırın:
```bash
python frontend.py
```

## 📂 Dosya Yapısı

*   `backand.py`: Veri modellerini (Egitmen, Ogrenci, Kurs) ve iş mantığını (`PlatformManager`) içeren dosya.
*   `frontend.py`: CustomTkinter kullanılarak oluşturulmuş görsel arayüz dosyası.

## 🧪 Örnek Veri
Sistem ilk açıldığında test amaçlı olarak:
*   2 Eğitmen
*   3 Kurs
*   2 Öğrenci
ve bazı örnek kayıtlarla birlikte yüklenir.

## ⚠️ Önemli Notlar
*   Bir eğitmeni silebilmek için önce o eğitmenin verdiği kursları silmeniz veya eğitmenini değiştirmeniz gerekir.
*   Bir öğrenci silindiğinde, kayıtlı olduğu kurslardaki kontenjanlar otomatik olarak 1 artırılır.
*   Aynı öğrenci aynı kursa birden fazla kez kaydedilemez.

---
*Bu proje eğitim amaçlı geliştirilmiştir.*