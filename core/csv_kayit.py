import csv
import os

csv_dosyasi = "log_kayitlari.csv"

def log_kayit(data):
    file_exists = os.path.isfile(csv_dosyasi)
    with open(csv_dosyasi, mode='a', newline='', encoding='utf-8') as a:
        writer = csv.writer(a)
        if not file_exists:
            writer.writerow(["Sınıflandırma", "Tarih", "Mesaj"])  
        writer.writerow(data)