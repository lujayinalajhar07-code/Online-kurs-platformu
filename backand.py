"""
============================================================
  ONLINE KURS PLATFORMU - Sistem Dokümantasyonu
============================================================

GENEL BAKIŞ
  Bu sistem, bir online eğitim platformunun temel işlevlerini yönetir.
  Eğitmenler, Kurslar ve Öğrenciler arasındaki ilişkileri OOP prensiplerine
  uygun olarak modellemekte ve Tkinter tabanlı modern bir GUI sunmaktadır.

SENARYO ÖZETİ
  1. Platform yöneticisi sisteme eğitmen ekler.
  2. Eğitmen bilgileriyle yeni kurslar oluşturulur (kontenjan belirlenir).
  3. Öğrenciler sisteme kaydedilir (e-posta validasyonu yapılır).
  4. Öğrenciler mevcut kurslara atanır (mükerrer kayıt ve kontenjan kontrolü).
  5. Tüm veriler anlık olarak arayüzde güncellenir.

DEMO VERİ
  Açılışta 2 Eğitmen, 3 Kurs ve 2 Öğrenci otomatik yüklenir.
  Bazı örnek kayıtlar da önceden yapılmış olarak gelir.

KULLANIM
  python online_kurs_platformu.py

GELİŞTİRİCİ NOTLARI
  - OOP Encapsulation, gettersetter, composition kullanıldı.
  - Veri yapıları O(1) erişim için dict; ilişkisel veri için list.
  - GUI Tkinter + ttk (sade, modern, light-mode).
  - Hata yönetimi Her kritik noktada tryexcept ve messagebox.

============================================================
"""

import re


# ============================================================
#  BÖLÜM 1 BACKEND  İŞ MANTIĞI SINIFLARI
# ============================================================

class Egitmen:
    """
    Eğitmen sınıfı - Platformdaki kurs eğitmenlerini temsil eder.
    Nitelikler encapsulation ile korunmaktadır.
    """

    def __init__(self, egitmen_id: str, ad: str, uzmanlik: str):
        """
        Eğitmen nesnesini başlatır.
        param egitmen_id Benzersiz eğitmen kimliği
        param ad Eğitmenin tam adı
        param uzmanlik Uzmanlık alanı (örn. 'Python', 'Web Tasarımı')
        """
        self.__egitmen_id = egitmen_id
        self.__ad = ad
        self.__uzmanlik = uzmanlik

    # --- GETTER METODLARI ---
    def get_egitmen_id(self) -> str:
        return self.__egitmen_id

    def get_ad(self) -> str:
        return self.__ad

    def get_uzmanlik(self) -> str:
        return self.__uzmanlik

    # --- SETTER METODLARI ---
    def set_ad(self, yeni_ad: str):
        if yeni_ad.strip():
            self.__ad = yeni_ad
        else:
            raise ValueError("Eğitmen adı boş olamaz.")

    def set_uzmanlik(self, yeni_uzmanlik: str):
        if yeni_uzmanlik.strip():
            self.__uzmanlik = yeni_uzmanlik
        else:
            raise ValueError("Uzmanlık alanı boş olamaz.")

    def __str__(self) -> str:
        return f"{self.__ad} ({self.__uzmanlik})"


class Ogrenci:
    """
    Öğrenci sınıfı - Platforma kayıtlı öğrencileri temsil eder.
    E-posta validasyonu ve kayıtlı kurs takibi içerir.
    """

    def __init__(self, ogrenci_id: str, ad: str, email: str):
        """
        Ogrenci nesnesini başlatır.
        :param ogrenci_id: Benzersiz öğrenci kimliği
        :param ad: Öğrencinin tam adı
        :param email: Geçerli e-posta adresi
        """
        self.__ogrenci_id = ogrenci_id
        self.__ad = ad
        self.__email = self.__email_dogrula(email)
        self.__kayitli_kurslar = []  # Öğrencinin kayıtlı olduğu Kurs nesnelerinin listesi

    def __email_dogrula(self, email: str) -> str:
        """
        E-posta formatını regex ile doğrular.
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if re.match(pattern, email):
            return email
        raise ValueError(f"Geçersiz e-posta formatı '{email}'")

    # --- GETTER METODLARI ---
    def get_ogrenci_id(self) -> str:
        return self.__ogrenci_id

    def get_ad(self) -> str:
        return self.__ad

    def get_email(self) -> str:
        return self.__email

    def get_kayitli_kurslar(self) -> list:
        """
        Öğrencinin kayıtlı olduğu kursların kopyasını döndürür.
        """
        return list(self.__kayitli_kurslar)

    # --- SETTER METODLARI ---
    def set_ad(self, yeni_ad: str):
        if yeni_ad.strip():
            self.__ad = yeni_ad
        else:
            raise ValueError("Öğrenci adı boş olamaz.")

    def set_email(self, yeni_email: str):
        self.__email = self.__email_dogrula(yeni_email)

    def kurs_ekle(self, kurs):
        """
        Öğrencinin kurs listesine yeni bir kurs ekler (iç kullanım).
        """
        self.__kayitli_kurslar.append(kurs)

    def kurs_listesi(self) -> list:
        """
        Öğrencinin kayıtlı olduğu kursları döndürür.
        :return: Kurs nesnelerinin listesi
        """
        return self.get_kayitli_kurslar()

    def __str__(self) -> str:
        return f"{self.__ad} {self.__email}"


class Kurs:
    """
    Kurs sınıfı - Platformdaki eğitim kurslarını temsil eder.
    Kontenjan ve mükerrer kayıt kontrolü bu sınıf tarafından yönetilir.
    """

    def __init__(self, kurs_id: str, kurs_adi: str, egitmen: 'Egitmen', kontenjan: int):
        """
        Kurs nesnesini başlatır.
        :param kurs_id: Benzersiz kurs kimliği
        :param kurs_adi: Kursun adı
        :param egitmen: Kursu veren Eğitmen nesnesi
        :param kontenjan: Maksimum kayıt kapasitesi
        """
        if not isinstance(egitmen, Egitmen):
            raise TypeError("egitmen parametresi bir Egitmen nesnesi olmalıdır.")
        if kontenjan <= 0:
            raise ValueError("Kontenjan 0'dan büyük olmalıdır.")

        self.__kurs_id = kurs_id
        self.__kurs_adi = kurs_adi
        self.__egitmen = egitmen
        self.__kontenjan = kontenjan
        self.__kayitli_ogrenciler = []  # Kursa kayıtlı Öğrenci nesnelerinin listesi

    # --- GETTER METODLARI ---
    def get_kurs_id(self) -> str:
        return self.__kurs_id

    def get_kurs_adi(self) -> str:
        return self.__kurs_adi

    def get_egitmen(self) -> Egitmen:
        return self.__egitmen

    def get_kontenjan(self) -> int:
        return self.__kontenjan

    def get_kayitli_ogrenciler(self) -> list:
        """
        Kayıtlı öğrencilerin kopyasını döndürür.
        """
        return list(self.__kayitli_ogrenciler)

    def get_dolu_mu(self) -> bool:
        """
        Kursun dolu olup olmadığını döndürür.
        """
        return self.__kontenjan <= 0

    # --- SETTER METODLARI ---
    def set_kurs_adi(self, yeni_ad: str):
        if yeni_ad.strip():
            self.__kurs_adi = yeni_ad
        else:
            raise ValueError("Kurs adı boş olamaz.")

    def ogrenci_kaydet(self, ogrenci: 'Ogrenci') -> bool:
        """
        Öğrenciyi kursa kaydeder. İki kritik kontrol yapar:
        1. Mükerrer kayıt kontrolü: Öğrenci daha önce kayıtlı mı?
        2. Kontenjan kontrolü: Yer var mı?

        :param ogrenci: Kaydedilecek Öğrenci nesnesi
        :return: Başarılıysa True
        :raises ValueError: Mükerrer kayıt veya kontenjan doluysa
        """
        # Kontrol 1: Mükerrer kayıt
        kayitli_idler = [o.get_ogrenci_id() for o in self.__kayitli_ogrenciler]
        if ogrenci.get_ogrenci_id() in kayitli_idler:
            raise ValueError(
                f"{ogrenci.get_ad()} adlı öğrenci '{self.__kurs_adi}' kursuna zaten kayıtlıdır!"
            )

        # Kontrol 2: Kontenjan
        if self.__kontenjan <= 0:
            raise ValueError(
                f"{self.__kurs_adi} kursu için kontenjan dolmuştur! Yeni kayıt alınamaz."
            )

        # Kayıt işlemi
        self.__kayitli_ogrenciler.append(ogrenci)
        self.__kontenjan -= 1
        ogrenci.kurs_ekle(self)
        return True

    def __str__(self) -> str:
        return f"{self.__kurs_adi} | Eğitmen: {self.__egitmen.get_ad()} | Kontenjan: {self.__kontenjan}"


class PlatformManager:
    """
    Platform Yöneticisi - Tüm sistemi merkezi olarak yöneten ana sınıf.
    Eğitmen, Öğrenci ve Kurs verilerini O(1) hızında dictionary'lerde tutar.
    """

    def __init__(self):
        """
        PlatformManager başlatılır, boş sözlükler oluşturulur.
        """
        self.__kurslar_dict = {}     # {kurs_id: Kurs nesnesi}
        self.__ogrenciler_dict = {}  # {ogrenci_id: Öğrenci nesnesi}
        self.__egitmenler_dict = {}  # {egitmen_id: Eğitmen nesnesi}
        self.__id_sayaci = {"kurs": 0, "ogrenci": 0, "egitmen": 0}

    # --- ID ÜRETME ---
    def __yeni_id_uret(self, tur: str) -> str:
        """
        Belirtilen tür için benzersiz bir ID üretir.
        """
        self.__id_sayaci[tur] += 1
        return f"{tur[0].upper()}{self.__id_sayaci[tur]:03d}"

    # --- EĞİTMEN İŞLEMLERİ ---
    def egitmen_ekle(self, ad: str, uzmanlik: str) -> Egitmen:
        """
        Sisteme yeni bir eğitmen ekler.
        :return: Oluşturulan Egitmen nesnesi
        """
        if not ad.strip() or not uzmanlik.strip():
            raise ValueError("Eğitmen adı ve uzmanlık alanı boş olamaz.")
        egitmen_id = self.__yeni_id_uret("egitmen")
        egitmen = Egitmen(egitmen_id, ad.strip(), uzmanlik.strip())
        self.__egitmenler_dict[egitmen_id] = egitmen
        return egitmen

    def egitmenleri_getir(self) -> list:
        """
        Tüm eğitmenlerin listesini döndürür.
        """
        return list(self.__egitmenler_dict.values())

    def egitmen_getir(self, egitmen_id: str) -> Egitmen:
        """
        ID'ye göre eğitmen getirir.
        """
        if egitmen_id not in self.__egitmenler_dict:
            raise KeyError(f"{egitmen_id} ID'li eğitmen bulunamadı.")
        return self.__egitmenler_dict[egitmen_id]

    def egitmen_sil(self, egitmen_id: str):
        """
        ID'ye göre eğitmen siler. Eğer eğitmenin aktif kursu varsa hata döndürür.
        """
        if egitmen_id not in self.__egitmenler_dict:
            raise KeyError(f"{egitmen_id} ID'li eğitmen bulunamadı.")
        
        # Eğitmenin kursu olup olmadığını kontrol et
        for kurs in self.__kurslar_dict.values():
            if kurs.get_egitmen().get_egitmen_id() == egitmen_id:
                raise ValueError(f"Bu eğitmen '{kurs.get_kurs_adi()}' kursunu verdiği için silinemez. "
                                 "Önce ilgili kursu silmeli veya eğitmenini değiştirmelisiniz.")
        
        del self.__egitmenler_dict[egitmen_id]

    # --- KURS İŞLEMLERİ ---
    def kurs_ekle(self, kurs_adi: str, egitmen_id: str, kontenjan: int) -> 'Kurs':
        """
        Sisteme yeni bir kurs ekler.
        :param kurs_adi: Kurs başlığı
        :param egitmen_id: Eğitmeni belirleyen ID
        :param kontenjan: Maksimum öğrenci sayısı
        :return: Oluşturulan Kurs nesnesi
        """
        if not kurs_adi.strip():
            raise ValueError("Kurs adı boş olamaz.")
        egitmen = self.egitmen_getir(egitmen_id)
        kurs_id = self.__yeni_id_uret("kurs")
        kurs = Kurs(kurs_id, kurs_adi.strip(), egitmen, kontenjan)
        self.__kurslar_dict[kurs_id] = kurs
        return kurs

    def kurslari_getir(self) -> list:
        """
        Tüm kursların listesini döndürür.
        """
        return list(self.__kurslar_dict.values())

    def kurs_getir(self, kurs_id: str) -> 'Kurs':
        """
        ID'ye göre kurs getirir.
        """
        if kurs_id not in self.__kurslar_dict:
            raise KeyError(f"{kurs_id} ID'li kurs bulunamadı.")
        return self.__kurslar_dict[kurs_id]

    # --- ÖĞRENCİ İŞLEMLERİ ---
    def ogrenci_ekle(self, ad: str, email: str) -> 'Ogrenci':
        """
        Sisteme yeni bir öğrenci ekler. E-posta validasyonu Öğrenci sınıfında yapılır.
        :return: Oluşturulan Ogrenci nesnesi
        """
        if not ad.strip():
            raise ValueError("Öğrenci adı boş olamaz.")
        # E-posta benzersizlik kontrolü
        for ogr in self.__ogrenciler_dict.values():
            if ogr.get_email().lower() == email.strip().lower():
                raise ValueError(f"{email} e-posta adresi zaten sistemde kayıtlıdır.")
        ogrenci_id = self.__yeni_id_uret("ogrenci")
        ogrenci = Ogrenci(ogrenci_id, ad.strip(), email.strip())
        self.__ogrenciler_dict[ogrenci_id] = ogrenci
        return ogrenci

    def ogrencileri_getir(self) -> list:
        """
        Tüm öğrencilerin listesini döndürür.
        """
        return list(self.__ogrenciler_dict.values())

    def ogrenci_getir(self, ogrenci_id: str) -> 'Ogrenci':
        """
        ID'ye göre öğrenci getirir.
        """
        if ogrenci_id not in self.__ogrenciler_dict:
            raise KeyError(f"{ogrenci_id} ID'li öğrenci bulunamadı.")
        return self.__ogrenciler_dict[ogrenci_id]

    def ogrenci_sil(self, ogrenci_id: str):
        """
        ID'ye göre öğrenci siler ve kayıtlı olduğu kursların kontenjanını boşaltır.
        """
        if ogrenci_id not in self.__ogrenciler_dict:
            raise KeyError(f"{ogrenci_id} ID'li öğrenci bulunamadı.")
        
        ogrenci = self.__ogrenciler_dict[ogrenci_id]
        
        # Kayıtlı olduğu kurslardan öğrenciyi çıkar ve kontenjanı artır
        for kurs in self.__kurslar_dict.values():
            if ogrenci in kurs.get_kayitli_ogrenciler():
                kurs._Kurs__kayitli_ogrenciler.remove(ogrenci)
                kurs._Kurs__kontenjan += 1
                
        del self.__ogrenciler_dict[ogrenci_id]

    # --- KAYIT İŞLEMİ ---
    def ogrenci_kursa_kaydet(self, ogrenci_id: str, kurs_id: str) -> str:
        """
        Belirtilen öğrenciyi belirtilen kursa kaydeder.
        Tüm kontroller (mükerrer kayıt, kontenjan) Kurs.ogrenci_kaydet() metodunda yapılır.
        :return: Başarı mesajı
        """
        ogrenci = self.ogrenci_getir(ogrenci_id)
        kurs = self.kurs_getir(kurs_id)
        kurs.ogrenci_kaydet(ogrenci)
        return (f"✅ '{ogrenci.get_ad()}' öğrencisi '{kurs.get_kurs_adi()}' kursuna "
                f"başarıyla kaydedildi! Kalan kontenjan: {kurs.get_kontenjan()}")

    def demo_veri_yukle(self):
        """
        Sistem açıldığında test için örnek veriler yükler.
        """
        # Eğitmenler
        e1 = self.egitmen_ekle("Dr. Ayşe Kara", "Python & Yapay Zeka")
        e2 = self.egitmen_ekle("Murat Demir", "Web Geliştirme")

        # Kurslar
        k1 = self.kurs_ekle("Python ile Veri Bilimi", e1.get_egitmen_id(), 3)
        k2 = self.kurs_ekle("Django ile Web Uygulamaları", e2.get_egitmen_id(), 2)
        k3 = self.kurs_ekle("Makine Öğrenmesi Temelleri", e1.get_egitmen_id(), 5)

        # Öğrenciler
        o1 = self.ogrenci_ekle("Ali Yılmaz", "ali.yilmaz@example.com")
        o2 = self.ogrenci_ekle("Zeynep Çelik", "zeynep.celik@example.com")

        # Örnek kayıtlar
        k1.ogrenci_kaydet(o1)
        k3.ogrenci_kaydet(o1)
        k2.ogrenci_kaydet(o2)