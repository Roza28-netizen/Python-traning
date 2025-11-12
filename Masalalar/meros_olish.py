# class Student:
#     def __init__ (self, ismi, yoshi, kursi):
#         self.ismi = ismi
#         self.yoshi = yoshi
#         self.kursi = kursi

#     def get_info(self):
#         return f"Talaba ismi: {self.ismi} \nYoshi: {self.yoshi} \nKursi: {self.kursi}"
    

# class Talaba(Student):
#     def __init__ (self, ismi, yoshi, kursi, manzili):
#         super().__init__ (ismi, yoshi, kursi)
#         self.manzili = manzili

#     def get_about(self):
#         return f"{self.get_info()} \nManzili: {self.manzili}"
    
# talaba1 = Talaba("Ro'za", "15", "3", "Tuproqqal'a tumani, Saxovat maxallasi, Chilonzor ko'chasi, 21 uy")

# print(talaba1.get_about())



# №1
# class Avto:
#     def __init__ (self, model, rang, narxi):
#         self.model = model
#         self.rang = rang
#         self.narxi = narxi
    
#     def get_info(self):
#         return f"Avto modeli: {self.model} \nRangi: {self.rang} \nNarxi: {self.narxi}"
    

# class Mersedes(Avto):
#     def __init__ (self, model, rang, narxi, yil):
#         super().__init__ (model ,rang, narxi)
#         self.yil = yil

#     def get_about(self):
#         return f"{self.get_info()} \nYili: {self.yil}"

# avto1 = Mersedes("Mercedes-Benz AMG GT 63 S E Performance BRABUS", "Qora", "12 411 540 000 so'm", "2025")


# print(avto1.get_about())



# №2
# class Oquvchi:
#     def __init__ (self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh 

#     def get_info(self):
#         return f"Oquvchi ismi: {self.ism} \nYoshi: {self.yosh}"


# class Maktab(Oquvchi):
#     def __init__ (self, ism, yosh, maktab_nomi):
#         super().__init__ (ism, yosh)
#         self.maktab_nomi = maktab_nomi

#     def get_about(self):
#         return f"Maktab nomi: {self.maktab_nomi} \n{self.get_info()}"
    
# oquvchi1 = Maktab("Ro'za", "15", "2-son Sezov")

# print(oquvchi1.get_about())


# №3
# class Hayvon:
#     def __init__ (self, nomi, ovqati):
#         self.nomi = nomi
#         self.ovqati = ovqati

#     def get_info(self):
#         return f"Hayvon nomi: {self.nomi} \nOvqati: {self.ovqati}"


# class Ovoz(Hayvon):
#     def __init__ (self, nomi, ovqati, ovozi):
#         super().__init__ (nomi, ovqati)
#         self.ovozi = ovozi

#     def get_about(self):
#         return f"{self.get_info()} \nOvozi: {self.ovozi}"
    
# ovoz1 = Ovoz("Mushuk", "nam va quruq ovqat(mushuklar uchun)", "myau")
# ovoz2 = Ovoz("It", "nam va quruq ovqat(itlar uchun)", "vov-vov")

# print(ovoz1.get_about())
# print(ovoz2.get_about())



# №4
# class Avto:
#     def __init__ (self, model):
#         self.model = model

#     def get_info(self):
#         return f"Modeli: {self.model}"

# class Info(Avto):
#     def __init__ (self, model, rang):
#         super().__init__ (model)
#         self.rang = rang

#     def get_about(self):
#         return f"Avto haqida ma'lumot: \n{self.get_info()} \nRangi: {self.rang} "

# avto1 = Info("Mercedes-Benz AMG GT 63 S E Performance BRABUS", "Qora")
# print(avto1.get_about())


# №5
# class Talaba: 
#     def __init__ (self, nomi):
#         self.nomi = nomi

#     def get_info(self):
#         return f"Bakalavriat yoki Magistratura: {self.nomi}"
    
# class Info(Talaba):
#     def __init__ (self, nomi, familiya, ism, yosh, kurs):
#         super().__init__ (nomi)
#         self.familiya = familiya 
#         self.ism = ism
#         self.yosh = yosh
#         self.kurs = kurs

#     def get_about(self):
#         return f"{self.get_info()} \nFamiliya: {self.familiya} \nIsm: {self.ism} \nYosh: {self.yosh} \nKurs: {self.kurs}"

# talaba1 = Info("Magistratura", "Aniyazova", "Dinara", "20", "4")
# talaba2 = Info("Bakalavriat", "Fayzullayeva", "Ro'za", "22", "2")
# print(talaba1.get_about())
# print(talaba2.get_about())



# №6
# class Ustoz:
#     def __init__ (self, fan):
#         self.fan = fan

#     def get_info(self):
#         return f"Fan: {self.fan}"

# class Fan(Ustoz):
#     def __init__ (self, fan, ustoz_ismi, familiyasi, tugilgan_yili):
#         super().__init__ (fan)
#         self.ustoz_ismi = ustoz_ismi
#         self.familiyasi = familiyasi
#         self.tugilgan_yili = tugilgan_yili

#     def get_about(self):
#         return f"{self.get_info()} \nIsm: {self.ustoz_ismi} \nFamiliya: {self.familiyasi} \nTug'ilgan yil: {self.tugilgan_yili}"
    
# ustoz1 = Fan("Informatika", "O'lmas", "Xo'jabayev", "12.05.1980")
# print(ustoz1.get_about())



# №7
# class Texnika:
#     def __init__ (self, brend):
#         self.brend = brend

#     def get_info(self):
#         return f"Brend nomi: {self.brend}"

# class Kompyuter(Texnika):
#     def __init__ (self, brend, model, yil, rang):
#         super().__init__ (brend)
#         self.model = model
#         self.yil = yil 
#         self.rang = rang

#     def get_about(self):
#         return f"{self.get_info()} \nModel: {self.model} \nYil: {self.yil} \nRang: {self.rang}"

# texnika1 = Kompyuter("HP", "HP 255 ", "2021", "Oq")
# print(texnika1.get_about())



# №8
# class BankHisob:
#     def __init__ (self, familiya, ism, balans):
#         self.familiya = familiya 
#         self.ism = ism 
#         self.balans = balans

#     def get_info(self):
#         return f"HUMO Bank \nFamiliya: {self.familiya} \nIsm: {self.ism} \nSizni balansingiz: {self.balans}"
    
# class Karta(BankHisob):
#     def __init__ (self, familiya, ism, balans, karta_raqam):
#         super().__init__ (familiya, ism, balans)
#         self.karta_raqam = karta_raqam
    
#     def get_about(self): 
#         return f"{self.get_info()} \nSizni karta raqamingiz: {self.karta_raqam}"
    
# karta1 = Karta("Fayzullayeva", "Ro'za", "1000000 so'm", "9860160127015752")
# print(karta1.get_about())


# №9
class 