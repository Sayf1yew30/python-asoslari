
#7-dars: Merosxo'rlik (meros) — Django asosining kaliti

#Django'da siz har safar noldan hamma narsani yozmaysiz, balki Django'ning tayyor klasslaridan meros olasiz (masalan: class Mahsulot(models.Model):).

#Merosxo'rlik qanday ishlaydi?  OtaKlass

class Foydalanuvchi:
    def __init__(self, ism, email):
        self.ism = ism
        self.email =email

    def salom(self):
        return f"salom, {self.ism}!"
#admin klassi foydalanuvchi klassidan meros olmoqda:
class Admin(Foydalanuvchi):
    def oshirish(self):
        return f" {self.ism} postni uchirdi ."
admin1 =Admin("sador", "sador@email.uz")
print(admin1.salom())
print(admin1.oshirish())

class Mahsulot:
    def __init__(self,nomi,narxi):
        self.nomi =nomi
        self.narxi =narxi
    def malumot_ber(self):
        return f" malumot_ber: {self.nomi}"
class Telefon(Mahsulot):
    def oshirish (self):
        return f"{self.nomi} quvvat olmoqda"
tel = Telefon("redmi 12" ,1500000)
print(tel.malumot_ber())
print(tel.oshirish())