#Ro'yxatlar ( list)Bir nechta ma'lumotni bitta o'zgaruvchida saqlash uchun kvadrat qavs paneli [...]:
mevalar=["olma", "anor", "banan", "shaftoli"]
print(mevalar[0]) #olma
mevalar.append("tarvuz") #ro'yxat oxiriga yangi element qo'shish
print(mevalar) #['olma', 'anor', 'banan', 'shaftoli', 'tarvuz'


#forsikli (Takrorlash operatori)

#Ro'yxatdagi bir element ustida bir xil amal harakat uchun har bir narsa:

mevalar = ["olma","banan", "uzum"]
for meva in mevalar:
    print("menyaxshi kuraman:", meva)

#while sikli Biror shart rost (True) bo‘lib turguncha kodni qayta-qayta ishlatadi:

son = 1
while son <=5:
    print("sanoq:", son) 
    son = son +1

bozorlik = []
for i in range(6):
    bozorlik.append(input(f"{i+1} -nimalar kerakligini yozing:              "))
print("\nSizning bozorlik ro'yxatingiz: ")
for mahsulot in bozorlik:
    print("-", mahsulot)