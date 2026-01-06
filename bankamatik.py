hesapA = {
    'ad': 'Hamza Erhan',
    'hesapNo': '123456',
    'bakiye': 5000,
    'ekHesap': 2500
}

EmirHesap = {
    'ad': 'Emir Biçen',
    'hesapNo': '123457',
    'bakiye': 4000,
    'ekHesap': 2000 
}

def paraCek(hesap, miktar):
    if (hesap['bakiye'] >= miktar):
        hesap['bakiye'] -= miktar
        print("Paranızı alabilirsiniz.")
    else:
        toplam = hesap['bakiye'] + hesap['ekHesap']
        
        if toplam >= miktar:
            ekHesapKullanimi = input('Ek hesap kullanılsın mı? (e/h): ')

            if ekHesapKullanimi == 'e':
                bakiye = hesap['bakiye']

                ekHesapKullanilacakMiktar = miktar - hesap['bakiye']
                hesap['bakiye'] = 0
                hesap['ekHesap'] -= ekHesapKullanilacakMiktar
                print("Paranızı alabilirsiniz.")
            elif ekHesapKullanimi == 'h':
                print(f"{hesap['hesapNo']} nolu hesabınızda {hesap['bakiye']} TL bakiye bulunmaktadır.")
            else: print("Hatalı tuşlama. İşlem sonlandırılıyor.")
        else:
            print('Üzgünüz bakiye yetersiz.')


def bakiyeSorgula(hesap):
    print(f"{hesap['hesapNo']} nolu hesabınızda {hesap['bakiye']} TL bulunmaktadır. Ek hesap limitiniz ise {hesap['ekHesap']} TL kadardır")

paraCek(hesapA, 5000)
bakiyeSorgula(hesapA)

print('*'*50)

paraCek(hesapA, 2000)
bakiyeSorgula(hesapA)