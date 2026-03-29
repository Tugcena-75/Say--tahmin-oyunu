import random 
print ("**********")
print ("Sayı Tahmin Oyununa Hoşgeldin! ")
print ("**********")

#hedef sayımızı 1 ve yüz arasında bilgisayara random seçtirdik.
hedef_sayi = random.randint(1,100)
tahmin_hakki = 5 

print ("Bakalım 5 hakta bilebilecek misin? Başarılar!")

# oyun döngüsü
while tahmin_hakki>0:
    #kullanıcıdan tahmin al
    tahmin= int(input("Senin Tahminin: "))

    if tahmin<hedef_sayi: 
        print("Daha büyük bir sayı söyle")
        tahmin_hakki -=1 # tahmin hakkını bir azalt 
    elif tahmin > hedef_sayi:
        print ("Daha küçük bir sayı söyle")
        tahmin_hakki -=1 
    else: 
        print("Tebrikler! Doğru bildin!")
        break # Döngüden çık, oyun bitti

    print(f"Kalan hakkın: {tahmin_hakki}")

# --- Oyun Sonu Kontrolü ---
if tahmin_hakki == 0:
    print("------------------------------")
    print(f"Hakkın bitti. Tuttuğum sayı: {hedef_sayi}")
    print("Oyun bitti!")
    print("------------------------------")

