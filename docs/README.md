# BIST-Man Dokümantasyon Dizini

Bu dizin, BIST-Man'in amacını, veri modelini ve entegrasyon sözleşmesini açıklar.

---

## 1. Güncel Ürün ve Entegrasyon Rehberleri

| Doküman | İçerik ve Amaç |
|---|---|
| **[ANA-MANTIK.md](ANA-MANTIK.md)** | **Temel Ürün Belgesi:** Haber toplama ile grafik alarmı arasındaki görev ayrımı; sessiz arşivleme prensipleri. |
| **[ALARM-BAGLAMI.md](ALARM-BAGLAMI.md)** | **Ana Sistem Sözleşmesi:** `kap_baglami_ekle` çağrısı, dönüş JSON şeması, hata yönetimi ve sözlük güvenliği. |
| **[VERI-KAYNAKLARI.md](VERI-KAYNAKLARI.md)** | **KAP ve Veri Akışı:** `/list/light` akışı, detay indirme kriterleri ve mali tablo sınırları. |
| **[DOGRULAMA-ADIMLARI.md](DOGRULAMA-ADIMLARI.md)** | **Kalite ve Test:** Yerel fixture'lar ile doğrulama adımları ve test protokolü. |

---

## 2. Deneyler ve Karar Gerekçeleri

- **[BAGLAM-PROVASI.md](BAGLAM-PROVASI.md):** 5 örnek bildirim üzerinde tekil hisse ve kanıt çıkarma deneyi.
- **[GONDERIM-AKISI.md](GONDERIM-AKISI.md):** Eski bağımsız bildirim mantığı ile yeni grafik alarmı bağlamı arasındaki mimari farklar.
- **[GERCEK-VERI-RAPORU.md](GERCEK-VERI-RAPORU.md):** Canlı KAP akışındaki şirket unvanı, OID ve hisse kodu eşleştirme bulguları.
- **[KOD-INCELEMESI.md](KOD-INCELEMESI.md):** Güvenlik, sertifika ve ağ dayanıklılığı notları.

---

## 3. Tarihsel Araştırma ve Deney Arşivi

Geçmiş aşamalarda yapılan ilk tasarım taslakları, TTM ve finansal oran deneyleri, kalibrasyon çıktıları ve önceki modeller [gecmis_arastirma/](gecmis_arastirma/) klasöründe arşivlenmiştir:
- `gecmis_arastirma/MIMARI.md`, `PLAN-V1.md`, `TASARIM-DETAY.md`: Eski ilk taslaklar.
- `gecmis_arastirma/dogrulama-sonuc.json`, `kalibrasyon-sonuc.md`: Geçmiş sentetik test ölçümleri.
- `gecmis_arastirma/kaynaklar/`: İlk aşamadaki veri sağlayıcı araştırmaları.
