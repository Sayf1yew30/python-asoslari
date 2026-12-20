#Backend dasturlashda (Django va APIlarda) ma'lumotlar JSON formatida almashadi. Pythonda esa bu lug'at ( dict) ko'rinishida ishlaydi.
#1. Lug‘at (dict) nima?

#Lug‘at ma’lumotlarni kalit: qiymat (key: value) juftligi shaklida jingalak qavs {} ichida saqlaydi:


talaba = {
    "ism": "Sardor",
    "yosh": 22,
    "kurs": "Python Backend"
}

print(talaba["ism"])            # Sardor
talaba["shahar"] = "Samarqand"  # yangi ma'lumot qo'shish
talaba["yosh"] = 23             # qiymatni o'zgartirish
for kalit, qiymat in talaba.items():
    print(f"{kalit}:{qiymat}")



profil ={
    "ism":input("isningizni kiriting:"),
    "yosh":int(input("yoshingizni kiriting:")),
    "kasb":input("kasbingizni kiriting:")
}
print(profil["ism"])
print(profil["yosh"])
print(profil["kasb"])
for kalit,qiymat in profil.items():
    print(f"{kalit}:{qiymat}")