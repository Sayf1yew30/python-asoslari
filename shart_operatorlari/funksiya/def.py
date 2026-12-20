#funksiya def Django'da siz yozadigan barcha barcha mantiq ( Views ) funksiyalar ko'rinishida bo'ladi. Funk - bu bir marta yozib qo'yib, kerak bo'lganda yordamcha chaqirib mumkin bo'lgan kod bloki.
# funksiya def kalit suzi bilan yaratiladi

def salom_ber(ism):
    print(f"Assalomu alaykum,{ism}!")
#funksiyani chaqiramiz :
salom_ber("sador")
salom_ber("ali")

#return natijani qaytarish Backendda funksiyalar tiklash ekranga printqilmaydi, balki hisoblangan natija returnorqali qaytaradi:

def yosh_hisobla(tugilgan_yil):
    yosh =2026-tugilgan_yil
    return yosh
mening_yoshim = yosh_hisobla(2002)
print("sizning yoshingiz:",mening_yoshim)

