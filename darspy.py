ism ="pulat "
yosh = 24
print( "salom ,qalaysiz " ,ism)
print ("yoshingiz",yosh)
# str string matin Qo'shtirnoq ( "..."yoki '...') ichida yoziladigan har qanday matn. Masalan: "Salom", "123".

# int integer butun sonlar 1,2,4,7,10,43
# float unlik kasr son 3.14 ,10.5, 32,3
# bool boolean mantiqiy tur True yoki False qiymatlarni oladi. Masalan: True, False
# Dastur foydalanuvchidan biror so'rashi uchun xususiyat narsasi.input()
ism  = input("Ismingizni kiriting: ")
print ("tanishganimdan xursandman", ism)
yosh=int(input("Yoshingiz nechida? ")) 
print ("yaxshi")
#(Eslatma: input() har doim ma’lumotni matn (str) ko‘rinishida qabul qiladi. Agar son kiritilsa, uni int() orqali songa aylantirish kerak: yosh = int(input("Yoshingiz nechida? "))). 

# mashq 
ism = input("ismingiz kim ?")
print ("tanishganimdan xursandman", ism)
tugilgan_yil = int(input("Tug'ilgan yilingiz "))
yosh = 2026 - tugilgan_yil

print(f"Salom, {ism}! Siz {yosh} yoshdasiz.")