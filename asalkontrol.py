# Asal kontrol oyunu?
sayi = int(input("Bir sayı giriniz: "))
asalmi = True

if sayi  == 1 :
    print("1 sayısı asal değildir.")

for i in range (2,sayi):
    if sayi%i == 0:
        asalmi = False

if asalmi:
    print("Sayı asaldır.")
else: print("Sayı asal değildir.")
