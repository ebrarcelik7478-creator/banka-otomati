def bakiye_goster(bakiye):
    print("\n MEVCUT BAKİYE")
    print("-" * 40)
    print(f"Bakiye: {bakiye} TL")

def para_yatır(bakiye):
    miktar = int(input("Yatırılacak miktar: "))

    if miktar <= 0:
        print("Geçersiz miktar!")
        return bakiye
    
    bakiye += miktar 
    print(miktar, "TL yatırıldı ✅")
    return bakiye

def para_cek(bakiye):
    miktar = int(input("Çekilecek miktar: "))

    if miktar <= 0:
        print("Geçersiz miktar!")
    elif miktar > bakiye:
        print("Yetersiz bakiye!")
    else:
        bakiye -= miktar
        print(miktar, "TL çekildi ✅")
        return bakiye
    

bakiye = 2000

while True:
    print("\n BANKA SİSTEMİ")
    print("1 - Bakiye Görüntüle")
    print("2 - Para Yatır")
    print("3 - Para Çek")
    print("4 - Çıkış")

    secim = input("Seçiminiz: ")

    if secim == "1":
        bakiye_goster(bakiye)

    elif secim == "2":
        bakiye = para_yatır(bakiye)
    elif secim == "3":
        bakiye = para_cek(bakiye)
    elif secim == "4":
        print("Sistemden Çıkılıyor...")
        break
    else:
        print("Geçersiz seçim!")