import sqlite3
from datetime import datetime


baglanti = sqlite3.connect("kutuphane.db")
imlec = baglanti.cursor()


imlec.execute("""
CREATE TABLE IF NOT EXISTS kitaplar(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kitap_adi TEXT,
    yazar TEXT,
    sayfa INTEGER,
    durum TEXT
)
""")

baglanti.commit()


def log_yaz(islem):
    dosya = open("log.txt", "a", encoding="utf-8")
    zaman = datetime.now()
    dosya.write(f"{zaman} -> {islem}\n")
    dosya.close()


class Kitap:

    def __init__(self, kitap_adi, yazar, sayfa, durum="Müsait"):
        self.kitap_adi = kitap_adi
        self.yazar = yazar
        self.sayfa = sayfa
        self.durum = durum


class Kutuphane:

    # KİTAP EKLEME
    def kitap_ekle(self):

        try:
            kitap_adi = input("Kitap adı: ").title()
            yazar = input("Yazar adı: ").title()
            sayfa = int(input("Sayfa sayısı: "))

            yeni_kitap = Kitap(kitap_adi, yazar, sayfa)

            veri = (
                yeni_kitap.kitap_adi,
                yeni_kitap.yazar,
                yeni_kitap.sayfa,
                yeni_kitap.durum
            )

            imlec.execute("""
            INSERT INTO kitaplar
            (kitap_adi, yazar, sayfa, durum)
            VALUES (?, ?, ?, ?)
            """, veri)

            baglanti.commit()

            print("\nKitap başarıyla eklendi!\n")

            log_yaz(f"Kitap eklendi: {kitap_adi}")

        except ValueError:
            print("Sayfa sayısı sayı olmalıdır!")

    
    def kitaplari_listele(self):

        imlec.execute("SELECT * FROM kitaplar")

        kitaplar = imlec.fetchall()

        if len(kitaplar) == 0:
            print("Kayıtlı kitap yok!")

        else:
            print("\n--- KİTAPLAR ---\n")

            for kitap in kitaplar:
                print(f"ID: {kitap[0]}")
                print(f"Kitap Adı: {kitap[1]}")
                print(f"Yazar: {kitap[2]}")
                print(f"Sayfa: {kitap[3]}")
                print(f"Durum: {kitap[4]}")
                print("-" * 30)

    
    def kitap_ara(self):

        aranacak = input("Aranacak kitap adı: ").title()

        imlec.execute(
            "SELECT * FROM kitaplar WHERE kitap_adi = ?",
            (aranacak,)
        )

        kitap = imlec.fetchone()

        if kitap:
            print("\nKitap bulundu!\n")
            print(f"Kitap Adı: {kitap[1]}")
            print(f"Yazar: {kitap[2]}")
            print(f"Sayfa: {kitap[3]}")
            print(f"Durum: {kitap[4]}")

        else:
            print("Kitap bulunamadı!")

    
    def kitap_sil(self):

        try:
            silinecek_id = int(input("Silinecek kitabın ID değeri: "))

            imlec.execute(
                "DELETE FROM kitaplar WHERE id = ?",
                (silinecek_id,)
            )

            baglanti.commit()

            print("Kitap silindi!")

            log_yaz(f"Kitap silindi. ID: {silinecek_id}")

        except ValueError:
            print("Lütfen sayı giriniz!")

    
    def kitap_odunc_al(self):

        try:
            kitap_id = int(input("Ödünç alınacak kitap ID: "))

            imlec.execute(
                "SELECT durum FROM kitaplar WHERE id = ?",
                (kitap_id,)
            )

            sonuc = imlec.fetchone()

            if sonuc:

                if sonuc[0] == "Müsait":

                    imlec.execute("""
                    UPDATE kitaplar
                    SET durum = 'Ödünç Verildi'
                    WHERE id = ?
                    """, (kitap_id,))

                    baglanti.commit()

                    print("Kitap ödünç alındı!")

                    log_yaz(f"Kitap ödünç alındı. ID: {kitap_id}")

                else:
                    print("Bu kitap zaten ödünç verilmiş!")

            else:
                print("Kitap bulunamadı!")

        except ValueError:
            print("Lütfen sayı giriniz!")


kutuphane = Kutuphane()


menu = {
    1: "Kitap Ekle",
    2: "Kitapları Listele",
    3: "Kitap Ara",
    4: "Kitap Sil",
    5: "Kitap Ödünç Al",
    6: "Çıkış"
}


while True:

    print("\n===== KÜTÜPHANE OTOMASYONU =====")

    for anahtar, deger in menu.items():
        print(f"{anahtar} - {deger}")

    try:
        secim = int(input("\nSeçiminiz: "))

        if secim == 1:
            kutuphane.kitap_ekle()

        elif secim == 2:
            kutuphane.kitaplari_listele()

        elif secim == 3:
            kutuphane.kitap_ara()

        elif secim == 4:
            kutuphane.kitap_sil()

        elif secim == 5:
            kutuphane.kitap_odunc_al()

        elif secim == 6:
            print("Program kapatılıyor...")
            break

        else:
            print("Geçersiz seçim yaptınız!")

    except ValueError:
        print("Lütfen sayı giriniz!")


baglanti.close()