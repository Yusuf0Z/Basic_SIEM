from asyncio import log
import time
from datetime import datetime
from config.config import KuralYukle
from core.csv_kayit import log_kayit

log_dosya_yolu = "/host/var/log/syslog"

def canli_izle():
    rules = KuralYukle("rules.yaml")

    with open(log_dosya_yolu, 'r', encoding='utf-8') as f:
        f.seek(0,2)
        try:
            while True:
                satir = f.readline()
                if not satir:
                    time.sleep(0.1) # Okunacak veri yoksa döngüyü 500 ms beklet
                    continue
                satir_lower= satir.lower()
                for rule in rules:
                    keywords = rule.get('keywords', [rule.get('keyword')])
                    if any(str(k).lower() in satir_lower for k in keywords):
                       timestamp = datetime.now().strftime('%d-%m-%Y %H:%M:%S')
                       row = [rule['classification'], timestamp, satir.strip()] 
                    log_kayit(row)
                    print(f"[{timestamp}] {rule['classification']}: {satir.strip()}")

        except KeyboardInterrupt:
            print("Canlı izleme sonlandırıldı.")

#loglar f e atandı
#dosya sonuna gidildi (f seek(0,2))
#okunan satır "satir" a atandı
#kurallar dosyası içindeki matchler kontrol edildi
#eşleşme varsa zaman damgası alındı ve csv ye yazıldı