# BIST-Man

**BIST-Man, ana sistemin grafik alarmına o hisseyle ilgili doğrulanmış KAP bağlamı eklemek içindir.** Alarmı kendisi üretmez; dışarıya doğrudan bildirim veya push mesajı göndermez. Ana sistem hisseyi ve grafik tetik zamanını verir; yerel SQLite arşivi o anda bilinen en güncel doğrulanmış gelişmeyi, yayın saati, kaynak bağlantısı ve şirket açıklama sıklığı profiliyle döndürür.

**[Amaç, veri toplama ve sınıflandırma: ana mantık belgesi →](docs/ANA-MANTIK.md)**

| Haber geldiğinde | Grafik alarmı geldiğinde |
|---|---|
| Kaydı ele, şirketi ve kanıtı doğrula, sessizce SQLite (WAL) arşivine yaz. Mesaj başlatma, yorum isteme. | `arsiv.alarm_baglami(hisse, alarm_zamani)` ile arşivi salt-okunur oku. Varsa doğrulanmış gelişmeyi ana sistemin **mevcut** grafik yorum isteğine ekle. |

---

## Mimari ve Bileşenler

- **Sessiz KAP Toplayıcısı (`KapCollectorService`):** Arka planda çalışır; BIST şirket listesini önbellekler, KAP listesindeki tek hisse kanıtını doğrular, gerçek ilk gözlem saatiyle (`known_at`) arşive yazar ve eski kayıtları otomatik budar.
- **Yerel SQLite WAL Arşivi (`AlarmArchive`):** Eşzamanlı okuma/yazmaya uygun WAL modunda çalışır. Grafik alarmı anında `?mode=ro` (salt okunur) bağlantıyla sorgulanır; ana sistemi ve veritabanını kilitlemez.
- **Şirket Açıklama Alışkanlığı (`sirket_profili`):** Hissenin son 30 gün içinde ne sıklıkla bildirim yayınladığını (`seyrek`, `normal`, `sik`) raporlar.
- **Sessizlik Süresi (`sessizlik`):** Güncel haber bulunamadığında (`durum: "yok"`), hissenin son doğrulanmış KAP açıklamasından bu yana geçen süreyi gün bazında hesaplayarak habersiz hareketleri doğrular.
- **Seans Zamanı Sınıflandırması (`seans_durumu`):** Bildirimin BIST pay piyasası takvimindeki yerini (`seans_ici`, `seans_oncesi`, `seans_sonrasi`, `hafta_sonu`) etiketler.
- **Düzeltme Zinciri Bilgisi (`revizyon`):** Bildirim bir düzeltme/revizyon ise önceki hedef bildirim kimliği ve kaynağını ekler.
- **Arşiv Sağlık ve İstatistik Denetimi (`durum` / `stats`):** Sıfır harici bağımlılıkla arşivin güncelliğini, kayıt sayılarını ve şirket listesi tazeliğini gösterir.
- **Tek Dosya Üreticisi (`scripts/tek_dosya_uret.py`):** Ana sistemle tek uygulama ve tek dosya (`kap_baglam.py`) olarak birleşmek için çekirdek modülleri paketler (dış bağımlılık yalnız `httpx`).

---

## Hızlı Başlangıç

Python 3.11 veya üzeriyle depo kökünde:

```sh
# 1. Sanal ortam ve bağımlılıkları kur
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"

# 2. Demo KAP arşivini hazırla (ağ gerektirmez)
.venv/bin/python scripts/alarm_baglami.py hazirla-demo kap-demo.sqlite

# 3. Arşiv durumunu raporla
.venv/bin/python scripts/alarm_baglami.py durum kap-demo.sqlite

# 4. Grafik alarmı sorgusu yap (yayın anından önce ve sonra)
.venv/bin/python scripts/alarm_baglami.py sorgula kap-demo.sqlite MTRKS 2026-11-17T14:50:00+03:00
.venv/bin/python scripts/alarm_baglami.py sorgula kap-demo.sqlite MTRKS 2026-11-17T15:00:00+03:00

# 5. Ana sistem için bağımsız tek dosya üret
.venv/bin/python scripts/tek_dosya_uret.py kap_baglam.py --dogrula

# 6. Testleri çalıştır
.venv/bin/python -m pytest
```

---

## Kod ve Belge Düzeni

```
BIST--Man/
├── src/bistman/             # Çekirdek Python paketi
│   ├── alarm_context.py     # SQLite WAL arşiv deposu ve ana sistem okuma arayüzü
│   ├── collector.py         # Arka plan sessiz KAP toplayıcısı
│   ├── context_packet.py    # Kanıt paketi oluşturucu ve aday filtreleyici
│   ├── fundamentals.py      # Mali tablo ve ciro denetim modelleri
│   ├── ticker_map.py        # Şirket unvanı -> Hisse kodu eşleştirici
│   ├── triage.py            # Bildirim sınıfı ve konu yönlendirme (filtreleme)
│   ├── parsing/             # Metin, tarih, tutar ve kanıt ayrıştırıcılar
│   │   ├── evidence.py      # Şirket imzası, sözleşme, ceza ve olumsuzlama kuralları
│   │   ├── money.py         # Para birimi ve tutar tespiti
│   │   └── dates.py         # KAP tarih formatları ve TRT saat dilimi
│   └── sources/             # Canlı KAP istemcisi ve BIST şirket listesi çekici
│       ├── kap.py           # KAP HTTP istemcisi (exponential backoff & retry-after)
│       └── kap_companies.py # BIST hisse / MKK üye listesi çözümleyici
│
├── scripts/                 # Yardımcı araçlar ve üreticiler
│   ├── alarm_baglami.py     # CLI: demo yükleme, canlı tarama, durum ve sorgulama
│   └── tek_dosya_uret.py    # Ana sisteme tek dosya (kap_baglam.py) üretici
│
├── docs/                    # Mimari ve doğrulama belgeleri
│   ├── ANA-MANTIK.md        # Ürün felsefesi ve haber/alarm sorumluluk ayrımı
│   ├── ALARM-BAGLAMI.md     # Ana sistem entegrasyon örneği ve dönüş formatı
│   ├── VERI-KAYNAKLARI.md   # KAP verileri, limitler ve mali tablo sınırları
│   ├── DOGRULAMA-ADIMLARI.md# Test ve doğrulama süreçleri
│   └── README.md            # Belge okuma rehberi ve araştırma arşivi
│
└── tests/                   # Kapsamlı birim ve entegrasyon testleri (512 test)
```

---

## Önemli Not
Bu yazılım kişisel ve eğitim amaçlı araştırma aracıdır. Yatırım tavsiyesi içermez.
