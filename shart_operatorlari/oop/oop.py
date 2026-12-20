#📚 6-dars: OOP (Obyektga yo‘naltirilgan dasturlash) — Klasslar va Obyektlar
#Django’ga o‘tishdan oldingi eng muhim mavzu — bu OOP. Django’da ma’lumotlar bazasi jadvallari (Models) va sahifa mantiqlari (Views) aynan klasslar (class) yordamida yoziladi.

#1. class va __init__ nima?

#Klassni chizma (shablon), obyektni esa shu chizma asosida qurilgan tayyor uy deb tasavvur qiling.
#• __init__ — obyekt yaratilganda avtomatik ishga tushadigan maxsus funksiya (konstruktor).
#• self — yaratilayotgan obyektning o‘ziga ishora qiladi.
class foydalanuvchi:
    def __init__(self,ism,email,yosh):
        self.ism = ism
        self.email = email
        self.yosh =yosh
    def malumot_ber(self):
        return f" Foydalanuvchi: {self.ism},Email: {self.email}, yosh: {self.yosh}"

# kassdan obyekt yaratamiz:
user1 = foydalanuvchi("Sardor","sardor@example.com",25)
print(user1.malumot_ber())

class mahsulot:
    def __init__(self, nomi, narxi):
        self.nomi = nomi
        self.narxi =narxi
    def malumot_ber(self):
        return f"maxsulot: {self.nomi}, narxi: {self.narxi} sum:"
tel = mahsulot("redmi 12",1000000)
print(tel.malumot_ber())