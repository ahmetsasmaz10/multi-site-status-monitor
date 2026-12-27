# Çoklu Site Durum İzleyici (Multi-Site Status Monitor)

Python standart kütüphaneleri (`urllib`, `json`, `time`, `datetime`) kullanılarak geliştirilmiş, verilen URL listesinin HTTP durum kodlarını, yanıt sürelerini ve erişilebilirlik durumunu analiz edip yapılandırılmış JSON raporu üreten bir izleme aracıdır.

## Özellikler
- `urller.txt` dosyasındaki adresleri otomatik okur.
- `NoRedirectHandler` ile `301/302` yönlendirmelerini takip etmeden doğrudan durum kodunu yakalar.
- `time.perf_counter()` ile milisaniye cinsinden yanıt süresi ölçer.
- Her bulgu için `severity` (`INFO`, `LOW`, `MEDIUM`, `HIGH`) ve aksiyon `öneri`si üretir.
- Sonuçları zaman damgalı JSON raporu olarak kaydeder.

## Kullanım
```bash
python site_izleyicisi.py
```

> **Not:** Tüm testler yalnızca izole yerel laboratuvar ortamında (VirtualBox / Metasploitable) gerçekleştirilmiştir.
