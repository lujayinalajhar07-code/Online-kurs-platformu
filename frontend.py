import tkinter as tk
from tkinter import ttk, messagebox
import customtkinter as ctk
from datetime import datetime
from backand import PlatformManager

# ============================================================
#  BÖLÜM 2 FRONTEND  GUI SINIFI
# ============================================================

class OnlineKursPlatformuApp:
    """
    Ana GUI sınıfı - Tkinter tabanlı Online Kurs Platformu arayüzü.
    Light-mode, ferah renkler, sekmeli (tabbed) düzen kullanır.
    """

    # Renk paleti
    RENKLER = {
        "bg":           "#FFFFFF",
        "sidebar_bg":   "#1A2E4A",
        "panel":        "#FFFFFF",
        "border":       "#DDE3ED",
        "mavi":         "#2563EB",
        "mavi_hover":   "#1D4ED8",
        "yesil":        "#16A34A",
        "yesil_hover":  "#15803D",
        "kirmizi":      "#DC2626",
        "turuncu":      "#EA580C",
        "metin":        "#1E293B",
        "metin_acik":   "#64748B",
        "beyaz":        "#FFFFFF",
        "input_bg":     "#F1F5F9",
        "baslik_beyaz": "#FFFFFF",
        "vurgu":        "#EFF6FF",
    }
    DEFAULT_PAD = 20

    def __init__(self, root: ctk.CTk):
        """
        Ana pencereyi ve PlatformManager'ı başlatır.
        """
        self.root = root
        self.manager = PlatformManager()
        self.manager.demo_veri_yukle()
        
        # CustomTkinter Ayarları
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self._pencere_ayarla()
        self._stiller_tanimla()
        self._arayuz_olustur()
        self._tablolari_guncelle()

    def _pencere_ayarla(self):
        """
        Ana pencere başlık, boyut ve arka plan ayarları.
        """
        self.root.title("🎓 Online Kurs Platformu")
        self.root.geometry("1100x720")
        self.root.minsize(1000, 650)
        self.root.configure(bg=self.RENKLER["bg"])
        self.root.resizable(True, True)

    def _stiller_tanimla(self):
        """
        ttk widget stillerini özelleştirir.
        """
        stil = ttk.Style()
        stil.theme_use("clam")

        # Treeview (tablo) stili
        stil.configure("Tablo.Treeview",
                        background=self.RENKLER["panel"],
                        foreground=self.RENKLER["metin"],
                        rowheight=32,
                        fieldbackground=self.RENKLER["panel"],
                        borderwidth=0,
                        font=("Segoe UI", 10))
        stil.configure("Tablo.Treeview.Heading",
                        background=self.RENKLER["vurgu"],
                        foreground=self.RENKLER["mavi"],
                        font=("Segoe UI", 10, "bold"),
                        borderwidth=1,
                        relief="flat")
        stil.map("Tablo.Treeview",
                 background=[("selected", self.RENKLER["mavi"])],
                 foreground=[("selected", self.RENKLER["beyaz"])])

        # Combobox stili
        stil.configure("TCombobox", padding=6)

    # --------------------------------------------------------
    #  ANA ARAYÜZ YAPISI
    # --------------------------------------------------------

    def _arayuz_olustur(self):
        """
        Ana arayüz bileşenlerini oluşturur Sidebar + İçerik.
        """
        # Ana çerçeve
        ana_cerceve = ctk.CTkFrame(self.root, fg_color=self.RENKLER["bg"], corner_radius=0)
        ana_cerceve.pack(fill=tk.BOTH, expand=True)

        # Sol sidebar
        self._sidebar_olustur(ana_cerceve)

        # İçerik alanı
        self.icerik_cerceve = ctk.CTkFrame(ana_cerceve, fg_color=self.RENKLER["bg"], corner_radius=0)
        self.icerik_cerceve.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=25, pady=25)

        # Sekmeli yapı (CTkTabview)
        self.notebook = ctk.CTkTabview(
            self.icerik_cerceve, 
            fg_color=self.RENKLER["panel"], 
            segmented_button_fg_color=self.RENKLER["sidebar_bg"],
            border_width=1,
            border_color=self.RENKLER["border"]
        )
        self.notebook.pack(fill=tk.BOTH, expand=True)

        # Sekmeleri Ekle
        # استبدلي الجزء القديم بهذا
        self.notebook.add("Egitmen")
        self.notebook.add("Kurs")
        self.notebook.add("Ogrenci")
        self.notebook.add("Kayit")
        self.notebook.add("Rapor")
        self._egitmen_yonetimi_sekmesi_olustur()
        self._kurs_yonetimi_sekmesi_olustur()
        self._ogrenci_islemleri_sekmesi_olustur()
        self._kayit_islemleri_sekmesi_olustur()
        self._ozet_sekmesi_olustur()

    def _sidebar_olustur(self, ebeveyn):
        """
        Sol taraftaki renkli sidebar panelini oluşturur.
        """
        sidebar = ctk.CTkFrame(ebeveyn, fg_color=self.RENKLER["sidebar_bg"], width=220, corner_radius=0)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)

        # Logo alanı
        logo_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        logo_frame.pack(fill=tk.X)
        ctk.CTkLabel(logo_frame, text="🎓", font=("Segoe UI", 50)).pack(pady=(20, 0))
        ctk.CTkLabel(logo_frame, text="Kurs Platformu", font=("Segoe UI", 18, "bold"),
                     text_color=self.RENKLER["beyaz"]).pack(pady=(0, 20))

        # Ayraç
        ctk.CTkFrame(sidebar, fg_color="#2D4A6A", height=2, corner_radius=0).pack(fill=tk.X, padx=16, pady=10)

        # Menü butonları
        menu_items = [
            ("👨‍🏫  Eğitmen Yönetimi", "Egitmen"),
            ("📚  Kurs Yönetimi", "Kurs"),
            ("👤  Öğrenci İşlemleri", "Ogrenci"),
            ("✅  Kayıt İşlemleri", "Kayit"),
            ("📊  Özet Rapor", "Rapor"),
        ]
        for metin, tab_name in menu_items:
            btn = ctk.CTkButton(sidebar, text=metin, font=("Segoe UI", 13),
                                fg_color="transparent", text_color=self.RENKLER["beyaz"],
                                hover_color="#2D4A6A", anchor="w", height=45,
                                command=lambda t=tab_name: self.notebook.set(t))
            btn.pack(fill=tk.X, padx=15, pady=5)

        # Ayraç
        ctk.CTkFrame(sidebar, fg_color="#2D4A6A", height=2, corner_radius=0).pack(fill=tk.X, padx=16, pady=10)

        # Yenile butonu
        btn_yenile = ctk.CTkButton(sidebar, text="🔄  Tabloları Yenile",
                                   font=("Segoe UI", 13, "bold"),
                                   fg_color=self.RENKLER["mavi"],
                                   hover_color=self.RENKLER["mavi_hover"],
                                   command=self._tablolari_guncelle)
        btn_yenile.pack(fill=tk.X, padx=20, pady=20)

        # Alt tarih
        ctk.CTkLabel(sidebar, text=datetime.now().strftime("%d.%m.%Y"),
                     font=("Segoe UI", 11),
                     text_color="#64748B").pack(side=tk.BOTTOM, pady=16)

    # --------------------------------------------------------
    #  SEKME 0 EĞİTMEN YÖNETİMİ
    # --------------------------------------------------------

    def _egitmen_yonetimi_sekmesi_olustur(self):
        """
        Eğitmen ekleme ve silme işlemlerini içeren sekmeyi oluşturur.
        """
        sekme = self.notebook.tab("Egitmen")
        # EĞİTMEN EKLEME FORMU
        form_panel = self._panel_olustur(sekme, "➕ Yeni Eğitmen Ekle")
        form_panel.pack(fill=tk.X, pady=(0, 12))

        form_ici = ctk.CTkFrame(form_panel, fg_color="transparent")
        form_ici.pack(fill=tk.X, padx=16, pady=12)

        ctk.CTkLabel(form_ici, text="Ad Soyad", font=("Segoe UI", 12, "bold")).grid(row=0, column=0, padx=10, sticky="w")
        ctk.CTkLabel(form_ici, text="Uzmanlık", font=("Segoe UI", 12, "bold")).grid(row=0, column=2, padx=20, sticky="w")

        self.egitmen_ad_var = tk.StringVar()
        self.egitmen_uzmanlik_var = tk.StringVar()

        ctk.CTkEntry(form_ici, textvariable=self.egitmen_ad_var, width=250).grid(row=0, column=1, padx=10, pady=15)
        ctk.CTkEntry(form_ici, textvariable=self.egitmen_uzmanlik_var, width=250).grid(row=0, column=3, padx=10, pady=15)

        ctk.CTkButton(form_ici, text="Eğitmen Ekle", font=("Segoe UI", 12, "bold"), 
                      fg_color=self.RENKLER["turuncu"], width=140, height=35, 
                      command=self._egitmen_ekle).grid(row=0, column=4, padx=30, pady=15)

        # EĞİTMEN TABLOSU
        tablo_panel = self._panel_olustur(sekme, "📋 Mevcut Eğitmenler")
        tablo_panel.pack(fill=tk.BOTH, expand=True)

        sutunlar = ("ID", "Ad Soyad", "Uzmanlık Alanı")
        self.egitmen_tablosu = self._tablo_olustur(tablo_panel, sutunlar, genislikler=(80, 300, 400))
        
        ctk.CTkButton(tablo_panel, text="🗑️ Seçili Eğitmeni Sil", fg_color=self.RENKLER["kirmizi"],
                      command=self._egitmen_sil).pack(pady=10)

    def _egitmen_ekle(self):
        ad = self.egitmen_ad_var.get().strip()
        uzmanlik = self.egitmen_uzmanlik_var.get().strip()

        if not ad or not uzmanlik:
            messagebox.showwarning("Eksik Alan", "Lütfen tüm alanları doldurunuz.", parent=self.root)
            return

        try:
            self.manager.egitmen_ekle(ad, uzmanlik)
            self.egitmen_ad_var.set("")
            self.egitmen_uzmanlik_var.set("")
            self._tablolari_guncelle()
            messagebox.showinfo("Başarılı", f"✅ {ad} başarıyla eklendi.")
        except Exception as hata:
            messagebox.showerror("Hata", str(hata), parent=self.root)

    def _egitmen_sil(self):
        secili = self.egitmen_tablosu.selection()
        if not secili:
            messagebox.showwarning("Seçim Yapılmadı", "Lütfen silmek istediğiniz eğitmeni tablodan seçiniz.", parent=self.root)
            return
        
        egitmen_id = self.egitmen_tablosu.item(secili[0])['values'][0]
        egitmen_ad = self.egitmen_tablosu.item(secili[0])['values'][1]
        
        onay = messagebox.askyesno("Onay", f"'{egitmen_ad}' isimli eğitmeni silmek istediğinize emin misiniz?", parent=self.root)
        if onay:
            try:
                self.manager.egitmen_sil(egitmen_id)
                self._tablolari_guncelle()
                messagebox.showinfo("Başarılı", "Eğitmen başarıyla silindi.", parent=self.root)
            except Exception as hata:
                messagebox.showerror("Hata", str(hata), parent=self.root)

    # --------------------------------------------------------
    #  SEKME 1 KURS YÖNETİMİ
    # --------------------------------------------------------

    def _kurs_yonetimi_sekmesi_olustur(self):
        """
        Kurs ekleme formu ve kurs listesi tablosunu içeren sekmeyi oluşturur.
        """
        sekme = self.notebook.tab("Kurs")

        # Üst Form + Alt Tablo
        ust_cerceve = ctk.CTkFrame(sekme, fg_color="transparent")
        ust_cerceve.pack(fill=tk.X, pady=(0, 20))

        # KURS EKLEME FORMU
        form_panel = self._panel_olustur(ust_cerceve, "➕ Yeni Kurs Ekle")
        form_panel.pack(fill=tk.X)

        form_ici = ctk.CTkFrame(form_panel, fg_color="transparent")
        form_ici.pack(fill=tk.X, padx=16, pady=12)

        # Form alanları - grid düzeni
        ctk.CTkLabel(form_ici, text="Kurs Adı", font=("Segoe UI", 12, "bold")).grid(row=0, column=0, padx=10, sticky="w")
        ctk.CTkLabel(form_ici, text="Eğitmen", font=("Segoe UI", 12, "bold")).grid(row=0, column=2, padx=10, sticky="w")
        ctk.CTkLabel(form_ici, text="Kontenjan", font=("Segoe UI", 12, "bold")).grid(row=0, column=4, padx=10, sticky="w")

        self.kurs_adi_var = tk.StringVar()
        self.egitmen_sec_var = tk.StringVar()
        self.kontenjan_var = tk.StringVar(value=10)

        ctk.CTkEntry(form_ici, textvariable=self.kurs_adi_var, width=220).grid(row=0, column=1, padx=10, pady=15)
        
        self.egitmen_combo = ctk.CTkComboBox(form_ici, variable=self.egitmen_sec_var, width=220, state="readonly")
        self.egitmen_combo.grid(row=0, column=3, padx=10, pady=15)

        ctk.CTkEntry(form_ici, textvariable=self.kontenjan_var, width=80).grid(row=0, column=5, padx=10, pady=15)

        ctk.CTkButton(form_ici, text="Ders Oluştur", font=("Segoe UI", 12, "bold"), fg_color=self.RENKLER["mavi"], width=120, height=35,
                      command=self._kurs_ekle).grid(row=0, column=6, padx=20, pady=15)

        # KURS TABLOSU
        tablo_panel = self._panel_olustur(sekme, "📋 Mevcut Kurslar")
        tablo_panel.pack(fill=tk.BOTH, expand=True)

        sutunlar = ("ID", "Kurs Adı", "Eğitmen", "Uzmanlık", "Kontenjan", "Kayıtlı", "Durum")
        self.kurs_tablosu = self._tablo_olustur(tablo_panel, sutunlar,
                                                 genislikler=(60, 220, 150, 150, 80, 70, 80))

    def _kurs_ekle(self):
        # Kurs ekleme formunu işler ve Managerı çağırır.
        kurs_adi = self.kurs_adi_var.get().strip()
        egitmen_sec = self.egitmen_sec_var.get()
        kontenjan_str = self.kontenjan_var.get().strip()

        # Validasyon
        if not kurs_adi:
            messagebox.showwarning("Eksik Alan", "Lütfen kurs adını giriniz.", parent=self.root)
            return
        if not egitmen_sec:
            messagebox.showwarning("Eksik Alan", "Lütfen bir eğitmen seçiniz.", parent=self.root)
            return
        try:
            kontenjan = int(kontenjan_str)
            if kontenjan <= 0:
                raise ValueError()
        except ValueError:
            messagebox.showwarning("Geçersiz Değer", "Kontenjan pozitif bir tam sayı olmalıdır.",
                                   parent=self.root)
            return

        # ID'yi bul
        egitmen_id = egitmen_sec.split()[0].strip()
        try:
            kurs = self.manager.kurs_ekle(kurs_adi, egitmen_id, kontenjan)
            messagebox.showinfo("Başarılı",
                                f"✅ '{kurs.get_kurs_adi()}' kursu başarıyla eklendi!\n"
                                f"Kurs ID: {kurs.get_kurs_id()}", parent=self.root)
            self.kurs_adi_var.set("")
            self.kontenjan_var.set(10)
            self._tablolari_guncelle()
        except Exception as hata:
            messagebox.showerror("Hata", str(hata), parent=self.root)

    # --------------------------------------------------------
    #  SEKME 2 ÖĞRENCİ İŞLEMLERİ
    # --------------------------------------------------------

    def _ogrenci_islemleri_sekmesi_olustur(self):
        # Öğrenci kayıt formu ve öğrenci listesi tablosunu içeren sekmeyi oluşturur.
        sekme = self.notebook.tab("Ogrenci")

        # ÖĞRENCI EKLEME FORMU
        form_panel = self._panel_olustur(sekme, "➕ Yeni Öğrenci Ekle")
        form_panel.pack(fill=tk.X, pady=(0, 12))

        form_ici = ctk.CTkFrame(form_panel, fg_color="transparent")
        form_ici.pack(fill=tk.X, padx=16, pady=12)

        ctk.CTkLabel(form_ici, text="Ad Soyad", font=("Segoe UI", 12, "bold")).grid(row=0, column=0, padx=10, sticky="w")
        ctk.CTkLabel(form_ici, text="E-posta", font=("Segoe UI", 12, "bold")).grid(row=0, column=2, padx=20, sticky="w")

        self.ogrenci_ad_var = tk.StringVar()
        self.ogrenci_email_var = tk.StringVar()

        ctk.CTkEntry(form_ici, textvariable=self.ogrenci_ad_var, width=250).grid(row=0, column=1, padx=10, pady=15)
        ctk.CTkEntry(form_ici, textvariable=self.ogrenci_email_var, width=250).grid(row=0, column=3, padx=10, pady=15)

        ctk.CTkButton(form_ici, text="Öğrenci Kaydet", font=("Segoe UI", 12, "bold"), 
                      fg_color=self.RENKLER["yesil"], width=140, height=35, 
                      hover_color=self.RENKLER["yesil_hover"], command=self._ogrenci_ekle).grid(row=0, column=4, padx=30, pady=15)

        # ÖĞRENCİ TABLOSU
        tablo_panel = self._panel_olustur(sekme, "📋 Kayıtlı Öğrenciler")
        tablo_panel.pack(fill=tk.BOTH, expand=True)

        sutunlar = ("ID", "Ad Soyad", "E-posta", "Kayıtlı Kurs Sayısı", "Kursları")
        self.ogrenci_tablosu = self._tablo_olustur(tablo_panel, sutunlar,
                                                    genislikler=(60, 160, 200, 130, 320))

        ctk.CTkButton(tablo_panel, text="🗑️ Seçili Öğrenciyi Sil", fg_color=self.RENKLER["kirmizi"],
                      command=self._ogrenci_sil).pack(pady=10)

    def _ogrenci_ekle(self):
        # Öğrenci ekleme formunu işler.
        ad = self.ogrenci_ad_var.get().strip()
        email = self.ogrenci_email_var.get().strip()

        if not ad:
            messagebox.showwarning("Eksik Alan", "Lütfen öğrenci adını giriniz.", parent=self.root)
            return
        if not email:
            messagebox.showwarning("Eksik Alan", "Lütfen e-posta adresini giriniz.", parent=self.root)
            return

        try:
            ogrenci = self.manager.ogrenci_ekle(ad, email)
            messagebox.showinfo("Başarılı",
                                f"✅ '{ogrenci.get_ad()}' sisteme başarıyla eklendi!\n"
                                f"Öğrenci ID: {ogrenci.get_ogrenci_id()}", parent=self.root)
            self.ogrenci_ad_var.set("")
            self.ogrenci_email_var.set("")
            self._tablolari_guncelle()
        except Exception as hata:
            messagebox.showerror("Hata", str(hata), parent=self.root)

    def _ogrenci_sil(self):
        secili = self.ogrenci_tablosu.selection()
        if not secili:
            messagebox.showwarning("Seçim Yapılmadı", "Lütfen silmek istediğiniz öğrenciyi tablodan seçiniz.", parent=self.root)
            return
        
        ogrenci_id = self.ogrenci_tablosu.item(secili[0])['values'][0]
        ogrenci_ad = self.ogrenci_tablosu.item(secili[0])['values'][1]
        
        onay = messagebox.askyesno("Onay", f"'{ogrenci_ad}' isimli öğrenciyi ve tüm kurs kayıtlarını silmek istediğinize emin misiniz?", parent=self.root)
        if onay:
            try:
                self.manager.ogrenci_sil(ogrenci_id)
                self._tablolari_guncelle()
                messagebox.showinfo("Başarılı", "Öğrenci başarıyla silindi.", parent=self.root)
            except Exception as hata:
                messagebox.showerror("Hata", str(hata), parent=self.root)

    # --------------------------------------------------------
    #  SEKME 3 KAYIT İŞLEMLERİ
    # --------------------------------------------------------

    def _kayit_islemleri_sekmesi_olustur(self):
        # الوصول للتبويب الذي تم إنشاؤه مسبقاً في سطر 125
        sekme = self.notebook.tab("Kayit")

        # KAYIT FORMU PANELİ
        form_panel = self._panel_olustur(sekme, "🎯 Öğrenciyi Kursa Kaydet")
        form_panel.pack(fill=tk.X, pady=(0, 12))

        # İç içerik alanı (CustomTkinter Frame)
        form_ici = ctk.CTkFrame(form_panel, fg_color="transparent")
        form_ici.pack(fill=tk.X, padx=16, pady=12)

        # Öğrenci seçimi
        ctk.CTkLabel(form_ici, text="Öğrenci", font=("Segoe UI", 12, "bold")).grid(row=0, column=0, padx=10, sticky="w")
        self.kayit_ogrenci_var = tk.StringVar()
        self.kayit_ogrenci_combo = ctk.CTkComboBox(form_ici, variable=self.kayit_ogrenci_var, width=250, state="readonly")
        self.kayit_ogrenci_combo.grid(row=0, column=1, padx=10, pady=15)

        # Kurs seçimi
        ctk.CTkLabel(form_ici, text="Kurs", font=("Segoe UI", 12, "bold")).grid(row=0, column=2, padx=10, sticky="w")
        self.kayit_kurs_var = tk.StringVar()
        self.kayit_kurs_combo = ctk.CTkComboBox(form_ici, variable=self.kayit_kurs_var, width=250, state="readonly")
        self.kayit_kurs_combo.grid(row=0, column=3, padx=10, pady=15)

        # Kayıt Butonu
        ctk.CTkButton(form_ici, text="✅ Kaydet", font=("Segoe UI", 12, "bold"), 
                      fg_color=self.RENKLER["mavi"], width=120, height=35,
                      command=self._kayit_yap).grid(row=0, column=4, padx=20, pady=15)

        # KAYIT GEÇMİŞİ TABLOSU
        tablo_panel = self._panel_olustur(sekme, "📋 Kurs - Öğrenci İlişkileri")
        tablo_panel.pack(fill=tk.BOTH, expand=True)

        sutunlar = ("Kurs ID", "Kurs Adı", "Öğrenci ID", "Öğrenci Adı", "E-posta")
        self.kayit_tablosu = self._tablo_olustur(tablo_panel, sutunlar,
                                                  genislikler=(80, 220, 100, 180, 220))

    def _kayit_yap(self):
        # Seçilen öğrenciyi seçilen kursa kaydeder.
        ogrenci_sec = self.kayit_ogrenci_var.get()
        kurs_sec = self.kayit_kurs_var.get()

        if not ogrenci_sec:
            messagebox.showwarning("Eksik Seçim", "Lütfen bir öğrenci seçiniz.", parent=self.root)
            return
        if not kurs_sec:
            messagebox.showwarning("Eksik Seçim", "Lütfen bir kurs seçiniz.", parent=self.root)
            return

        ogrenci_id = ogrenci_sec.split()[0].strip()
        kurs_id = kurs_sec.split()[0].strip()

        try:
            mesaj = self.manager.ogrenci_kursa_kaydet(ogrenci_id, kurs_id)
            messagebox.showinfo("Kayıt Başarılı", mesaj, parent=self.root)
            self._tablolari_guncelle()
        except ValueError as hata:
            messagebox.showwarning("⚠️ Kayıt Uyarısı", str(hata), parent=self.root)
        except Exception as hata:
            messagebox.showerror("Hata", str(hata), parent=self.root)

    # --------------------------------------------------------
    #  SEKME 4 ÖZET RAPOR
    # --------------------------------------------------------

    def _ozet_sekmesi_olustur(self):
        # Platform istatistiklerini gösteren özet rapor sekmesi.
        self.ozet_sekme = self.notebook.tab("Rapor")

    def _ozet_guncelle(self):
        # Özet rapor sekmesinin içeriğini günceller.
        for widget in self.ozet_sekme.winfo_children():
            widget.destroy()

        kurslar = self.manager.kurslari_getir()
        ogrenciler = self.manager.ogrencileri_getir()
        egitmenler = self.manager.egitmenleri_getir()

        # İstatistik kartları
        kart_cerceve = tk.Frame(self.ozet_sekme, bg=self.RENKLER["bg"])
        kart_cerceve.pack(fill=tk.X, pady=(0, 16))

        istatistikler = [
            ("🎓", "Toplam Kurs", len(kurslar), self.RENKLER["mavi"]),
            ("👤", "Toplam Öğrenci", len(ogrenciler), self.RENKLER["yesil"]),
            ("👨‍🏫", "Toplam Eğitmen", len(egitmenler), self.RENKLER["turuncu"]),
            ("📝", "Toplam Kayıt",
             sum(len(k.get_kayitli_ogrenciler()) for k in kurslar),
             self.RENKLER["kirmizi"]),
        ]

        for emoji, baslik, deger, renk in istatistikler:
            kart = ctk.CTkFrame(kart_cerceve, fg_color=self.RENKLER["panel"], corner_radius=12)
            kart.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=6)
            ctk.CTkLabel(kart, text=emoji, font=("Segoe UI", 30)).pack(pady=(10, 0))
            ctk.CTkLabel(kart, text=str(deger), font=("Segoe UI", 28, "bold"), text_color=renk).pack()
            ctk.CTkLabel(kart, text=baslik, font=("Segoe UI", 12), text_color=self.RENKLER["metin_acik"]).pack(pady=(0, 10))

        # Kurs detay listesi
        detay_panel = self._panel_olustur(self.ozet_sekme, "📋 Kurs Detayları")
        detay_panel.pack(fill=tk.BOTH, expand=True)

        sutunlar = ("Kurs Adı", "Eğitmen", "Toplam Kontenjan Kullanımı", "Dolu mu")
        tablo = self._tablo_olustur(detay_panel, sutunlar,
                                    genislikler=(240, 160, 200, 80))

        for kurs in kurslar:
            kayitli = len(kurs.get_kayitli_ogrenciler())
            durum = "🔴 DOLU" if kurs.get_dolu_mu() else "🟢 Açık"
            tablo.insert("", "end", values=(
                kurs.get_kurs_adi(),
                kurs.get_egitmen().get_ad(),
                f"{kayitli} öğrenci | {kurs.get_kontenjan()} yer kaldı",
                durum
            ))

    # --------------------------------------------------------
    #  YARDIMCI METODLAR
    # --------------------------------------------------------

    def _panel_olustur(self, ebeveyn, baslik: str) -> tk.Frame:
        # Başlıklı beyaz kartpanel oluşturur.
        cerceve = tk.Frame(ebeveyn, bg=self.RENKLER["panel"],
                           relief="flat", bd=0)
        cerceve.pack(fill=tk.X, pady=(0, 8))

        # Panel başlığı
        baslik_cerceve = tk.Frame(cerceve, bg=self.RENKLER["mavi"], pady=8)
        baslik_cerceve.pack(fill=tk.X)
        tk.Label(baslik_cerceve, text=baslik, font=("Segoe UI", 10, "bold"),
                 bg=self.RENKLER["mavi"], fg="white",
                 padx=14).pack(side=tk.LEFT)

        return cerceve

    def _tablo_olustur(self, ebeveyn, sutunlar: tuple,
                       genislikler: tuple = None) -> ttk.Treeview:
        # Kayدırma çubuklu ttk Treeview tablosu oluşturur.
        cerceve = tk.Frame(ebeveyn, bg=self.RENKLER["panel"])
        cerceve.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        # Kayدırma çubuğu
        scrollbar_y = ttk.Scrollbar(cerceve, orient=tk.VERTICAL)
        scrollbar_x = ttk.Scrollbar(cerceve, orient=tk.HORIZONTAL)

        tablo = ttk.Treeview(cerceve, columns=sutunlar, show="headings",
                             style="Tablo.Treeview",
                             yscrollcommand=scrollbar_y.set,
                             xscrollcommand=scrollbar_x.set)
        scrollbar_y.config(command=tablo.yview)
        scrollbar_x.config(command=tablo.xview)

        # Sütun başlıkları ve genişlikler
        for i, sutun in enumerate(sutunlar):
            tablo.heading(sutun, text=sutun)
            genislik = genislikler[i] if genislikler else 120
            tablo.column(sutun, width=genislik, minwidth=60)

        tablo.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)

        # Alternatif satır rengi
        tablo.tag_configure("tek", background="#F8FAFC")
        tablo.tag_configure("cift", background=self.RENKLER["panel"])

        return tablo

    def _buton_olustur(self, ebeveyn, metin: str, komut, renk: str,
                       genislik: int = 12) -> tk.Button:
        # Standart stillendirilmiş buton oluşturur.
        return tk.Button(ebeveyn, text=metin, command=komut,
                         font=("Segoe UI", 10, "bold"),
                         bg=renk, fg="white", bd=0,
                         padx=12, pady=6, cursor="hand2",
                         width=genislik,
                         activebackground=self.RENKLER["mavi_hover"],
                         activeforeground="white",
                         relief="flat")

    # --------------------------------------------------------
    #  VERİ GÜNCELLEME
    # --------------------------------------------------------

    def _tablolari_guncelle(self):
        # Tüm Combobox'ları ve Treeview tablolarını güncel verilerle yeniler.
        self._egitmen_tablosunu_guncelle()
        self._kurs_tablosunu_guncelle()
        self._ogrenci_tablosunu_guncelle()
        self._kayit_tablosunu_guncelle()
        self._comboboxlari_guncelle()
        self._ozet_guncelle()

    def _egitmen_tablosunu_guncelle(self):
        for satir in self.egitmen_tablosu.get_children():
            self.egitmen_tablosu.delete(satir)
        
        for i, egitmen in enumerate(self.manager.egitmenleri_getir()):
            tag = "tek" if i % 2 else "cift"
            self.egitmen_tablosu.insert("", "end", tags=(tag,), values=(
                egitmen.get_egitmen_id(),
                egitmen.get_ad(),
                egitmen.get_uzmanlik()
            ))

    def _kurs_tablosunu_guncelle(self):
        # Kurslar tablosunu temizler ve güncel verilerle doldurur.
        for satir in self.kurs_tablosu.get_children():
            self.kurs_tablosu.delete(satir)

        for i, kurs in enumerate(self.manager.kurslari_getir()):
            kayitli_sayi = len(kurs.get_kayitli_ogrenciler())
            durum = "🔴 Dolu" if kurs.get_dolu_mu() else "🟢 Açık"
            tag = "tek" if i % 2 else "cift"
            self.kurs_tablosu.insert("", "end", tags=(tag,), values=(
                kurs.get_kurs_id(),
                kurs.get_kurs_adi(),
                kurs.get_egitmen().get_ad(),
                kurs.get_egitmen().get_uzmanlik(),
                kurs.get_kontenjan(),
                kayitli_sayi,
                durum
            ))

    def _ogrenci_tablosunu_guncelle(self):
        # Öğrenciler tablosunu temizler ve güncel verilerle doldurur.
        for satir in self.ogrenci_tablosu.get_children():
            self.ogrenci_tablosu.delete(satir)

        for i, ogr in enumerate(self.manager.ogrencileri_getir()):
            kurslar = ogr.kurs_listesi()
            kurs_adlari = ", ".join(k.get_kurs_adi() for k in kurslar) if kurslar else "—"
            tag = "tek" if i % 2 else "cift"
            self.ogrenci_tablosu.insert("", "end", tags=(tag,), values=(
                ogr.get_ogrenci_id(),
                ogr.get_ad(),
                ogr.get_email(),
                len(kurslar),
                kurs_adlari
            ))

    def _kayit_tablosunu_guncelle(self):
        # Kayıt ilişkileri tablosunu temizler ve güncel verilerle doldurur.
        for satir in self.kayit_tablosu.get_children():
            self.kayit_tablosu.delete(satir)

        i = 0
        for kurs in self.manager.kurslari_getir():
            for ogr in kurs.get_kayitli_ogrenciler():
                tag = "tek" if i % 2 else "cift"
                self.kayit_tablosu.insert("", "end", tags=(tag,), values=(
                    kurs.get_kurs_id(),
                    kurs.get_kurs_adi(),
                    ogr.get_ogrenci_id(),
                    ogr.get_ad(),
                    ogr.get_email()
                ))
                i += 1

    def _comboboxlari_guncelle(self):
        # Tüm Combobox listelerini güncel eğitmenöğrencikurs verileriyle doldurur.
        # Eğitmen Combobox (Kurs Yönetimi)
        egitmen_listesi = [
            f"{e.get_egitmen_id()} | {e.get_ad()} ({e.get_uzmanlik()})"
            for e in self.manager.egitmenleri_getir()
        ]
        self.egitmen_combo.configure(values=egitmen_listesi)
        if egitmen_listesi and not self.egitmen_sec_var.get():
            self.egitmen_combo.set(egitmen_listesi[0])

        # Öğrenci Combobox (Kayıت İşlemleri)
        ogrenci_listesi = [
            f"{o.get_ogrenci_id()} | {o.get_ad()} {o.get_email()}"
            for o in self.manager.ogrencileri_getir()
        ]
        self.kayit_ogrenci_combo.configure(values=ogrenci_listesi)
        if ogrenci_listesi:
            self.kayit_ogrenci_combo.set(ogrenci_listesi[0])

        # Kurs Combobox (Kayıت İşlemleri) - Sadece dolu olmayanlar
        kurs_listesi = [
            f"{k.get_kurs_id()} | {k.get_kurs_adi()} [Kontenjan: {k.get_kontenjan()}]"
            for k in self.manager.kurslari_getir()
        ]
        self.kayit_kurs_combo.configure(values=kurs_listesi)
        if kurs_listesi:
            self.kayit_kurs_combo.set(kurs_listesi[0])


# ============================================================
#  BÖLÜM 3 UYGULAMA GİRİŞ NOKTASI
# ============================================================

def main():
    # Ana fonksiyon - Tkinter penceresini başlatır.
    root = ctk.CTk()
    app = OnlineKursPlatformuApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()