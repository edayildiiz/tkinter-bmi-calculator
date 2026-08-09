import tkinter as tk

# Pencere Kurulumu
pencere = tk.Tk()
pencere.title("BMI Hesaplayıcı")
pencere.geometry("300x250")

# Kilo Elemanları
kilo_label = tk.Label(pencere, text="Kilonuz (kg):")
kilo_label.pack(pady=5)

kilo_entry = tk.Entry(pencere)
kilo_entry.pack(pady=5)

# Boy Elemanları
boy_label = tk.Label(pencere, text="Boyunuz (cm):")
boy_label.pack(pady=5)

boy_entry = tk.Entry(pencere)
boy_entry.pack(pady=5)


# 1. HESAPLAMA VE DURUM YAZDIRMA FONKSİYONU
def vki_hesapla(kilo, boy):
    boy_metre = boy / 100
    vki = kilo / (boy_metre**2)
    vki_yuvarlanmis = round(vki, 2)

    # Durum kontrolü (İf - Elif - Else)
    if vki < 18.5:
        durum = "Zayıf"
    elif 18.5 <= vki < 25:
        durum = "Normal Kilo"
    elif 25 <= vki < 30:
        durum = "Fazla Kilolu"
    else:
        durum = "Obez"

    print(f"Hesaplanan VKİ: {vki_yuvarlanmis} -> Durumunuz: {durum}")


# 2. BOYU OKUYAN VE HARF KONTROLÜ YAPAN FONKSİYON
def test_ett(kilo_degeri):
    boy_degeri = boy_entry.get()


    try:
        kilo_sayi = float(kilo_degeri)
        boy_sayi = float(boy_degeri)


        vki_hesapla(kilo_sayi, boy_sayi)

    except ValueError:
        print("⚠️ UYARI: Lütfen kilo ve boy alanlarına sadece sayı giriniz!")


# 3. KİLOYU OKUYAN FONKSİYON
def test_et():
    kilo_degeri = kilo_entry.get()
    test_ett(kilo_degeri)


# Buton ve Döngü
hesapla_btn = tk.Button(pencere, text="Hesapla", command=test_et)
hesapla_btn.pack(pady=10)

pencere.mainloop()






