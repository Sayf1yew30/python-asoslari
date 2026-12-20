#Shart operatorlari (if, elif, else)

 #Solishtirish operatorlari

#Shart tekshirish uchun quyidagi belgilar ishlatiladi:
# • == — tengmi? (E’tibor bering: bitta = qiymat beradi, ikkita == solishtiradi)
# • != — teng emasmi?
# • > — katta, < — kichik
# • >= — katta yoki teng, <= — kichik yoki teng

# 2. if, elif, else tuzilmasi
# 
# Pythonda shart ichidagi kod 4 ta probel (Tab) tashlab yoziladi:
yosh = int(input("Yoshingiz nechida? "))

if yosh < 7:
    print("siz hali bogcha yoshidasiz")
elif yosh < 18:
    print("siz hali maktab uquvchisisiz")
else:
    print("siz voyaga yetgansiz")    
 
#• if (agar): Birinchi shartni tekshiradi.
#
# • elif (aks holda agar): Oldingi shart yolg‘on bo‘lsa, keyingi shartni tekshiradi (istalgancha yozish mumkin).

# • else (aks holda): Yuqoridagi hech bir shart bajarilmasa ishlaydi.
print("kirish uchun parolni kiriting")
tugri_parol = "admin123452"
parol = input("parolni kiriting :")
if parol == tugri_parol:
    print("admin xush kelibsiz")
else:
    print("parol xato")

