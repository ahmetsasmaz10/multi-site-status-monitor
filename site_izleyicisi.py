import json
import time
import urllib.error
import urllib.request
from datetime import datetime


class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def değerlendir(status_code, response_time_ms, error_message):
    if error_message is not None:
        return "HIGH", "Hedef sunucuya erisilemiyor. Ag baglantisini, DNS ayarlarini ve servis durumunu kontrol edin."
    if status_code == 200:
        if response_time_ms > 2000:
            return "LOW", "Servis erisilebilir ancak yanit suresi yuksek. Sunucu yukunu ve veritabani sorgularini optimize edin."
        return "INFO", "Servis normal calisiyor ve yanit suresi kabul edilebilir seviyede."
    if status_code in (301, 302, 307, 308):
        return "INFO", "Yonlendirme tespit edildi. Hedef URL'nin guncel ve guvenli (HTTPS) oldugunu dogrulayin."
    if status_code == 403:
        return "MEDIUM", "Erisim engellendi. Yetkilendirme kurallarini, WAF politikalarini ve IP izinlerini gozden gecirin."
    if status_code == 404:
        return "MEDIUM", "Kaynak bulunamadi. Baglanti adresinin dogrulugunu veya kaldirilan dizinleri kontrol edin."
    if status_code >= 500:
        return "HIGH", "Sunucu tarafli hata olustu. Uygulama loglarini ve servis sagligini acilen inceleyin."
    return "LOW", "Beklenmeyen HTTP durum kodu alindi. Sunucu yanit basliklarini manuel olarak inceleyin."


def url_kontrol_et(url, timeout=5):
    opener = urllib.request.build_opener(NoRedirectHandler())
    request = urllib.request.Request(url, method="GET")
    baslangic = time.perf_counter()
    status_code = None
    error_message = None

    try:
        with opener.open(request, timeout=timeout) as response:
            status_code = response.getcode()
    except urllib.error.HTTPError as exc:
        status_code = exc.code
    except Exception as exc:
        error_message = str(exc)

    bitis = time.perf_counter()
    response_time_ms = round((bitis - baslangic) * 1000, 2)
    severity, oneri = değerlendir(status_code, response_time_ms, error_message)

    return {
        "url": url,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status_code": status_code,
        "response_time_ms": response_time_ms,
        "error": error_message,
        "severity": severity,
        "öneri": oneri,
    }


def url_listesini_oku(dosya_yolu):
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        return [satir.strip() for satir in dosya if satir.strip()]


def rapor_olustur(girdi_dosyasi, cikti_dosyasi):
    urller = url_listesini_oku(girdi_dosyasi)
    sonuclar = []

    for url in urller:
        sonuc = url_kontrol_et(url)
        sonuclar.append(sonuc)

    rapor = {
        "tarama_zamani": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "toplam_url": len(urller),
        "bulgular": sonuclar,
    }

    with open(cikti_dosyasi, "w", encoding="utf-8") as dosya:
        json.dump(rapor, dosya, ensure_ascii=False, indent=4)

    return rapor


if __name__ == "__main__":
    rapor_olustur("urller.txt", "rapor.json")