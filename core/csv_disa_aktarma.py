import csv
from datetime import datetime   

csv_dosyasi = "log_kayitlari.csv"

def tarihsel_disa_aktarma(baslangic,bitis):
    output_dosyasi = f"rapor_{baslangic}_to_{bitis}.csv"
    try:
        baslangic = datetime.strptime(baslangic, '%d-%m-%Y')
        bitis = datetime.strptime(bitis, '%d-%m-%Y')

        a = 0
        with open(csv_dosyasi, 'r', encoding='utf-8') as f_in, open(output_dosyasi, 'w', newline='', encoding='utf-8') as f_out:
            reader = csv.reader(f_in)
            writer = csv.writer(f_out)
            writer.writerow(next(reader))
            
            for row in reader:
                log_date = datetime.strptime(row[1].split(' ')[0], '%d-%m-%Y')
                if baslangic <= log_date <= bitis:
                    writer.writerow(row)
                    a += 1
        return a, output_dosyasi
    except ValueError:
        return -1, "Tarih formatı hatalı!"

