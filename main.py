from core.canli_izleme import canli_izle
from core.csv_disa_aktarma import tarihsel_disa_aktarma

def ana_menu():
    while True:
        print("1. Gerçek Zamanlı İzleme (Tail)")
        print("2. Rapor Oluştur (CSV)")
        print("3. Çıkış")

        secim = input("Lütfen bir işlem seçin (1-3): ")

        if secim == "1":
            print("Canlı izleme başlatılıyor...")
            canli_izle()
        elif secim == "2":
            print("CSV raporu oluşturuluyor...")
            baslangic = input(f"Başlangıç (GG-AA-YYYY):")
            bitis = input(f"Bitiş (GG-AA-YYYY):")
            count, msg = tarihsel_disa_aktarma(baslangic, bitis)
        elif secim == "3":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim, lütfen tekrar deneyin.")

if __name__ == "__main__":
    ana_menu()