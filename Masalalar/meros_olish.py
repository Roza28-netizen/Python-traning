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
# class Shaxs:
#     def __init__ (self, ism, familiya):
#         self.ism = ism 
#         self.familiya = familiya

#     def get_info(self):
#         return f"Ism: {self.ism} \nFamiliya: {self.familiya}"

# class Oqituvchi(Shaxs):
#     def __init__ (self, ism, familiya, yosh, fan):
#         super().__init__ (ism, familiya)
#         self.yosh = yosh 
#         self.fan = fan

#     def get_oqituvchi(self):
#         return f"{self.get_info()} \nYosh: {self.yosh} \nFan: {self.fan}"

# shaxs1 = Oqituvchi("Ro'za", "Fayzullayeva", "20", "Rus tili va Adabiyot")
# print(shaxs1.get_oqituvchi())



# №10
# class Mashina:
#     def __init__ (self, nomi, narxi, mashina_razmeri):
#         self.nomi = nomi 
#         self.narxi = narxi 
#         self.mashina_razmeri = mashina_razmeri

#     def get_info(self):
#         return f"Mashina haqida ma'lumot: \nMashina nomi: {self.nomi} \nMashina narxi: {self.narxi} \nMashina razmeri: {self.mashina_razmeri}"

# class Yuk_Mashina(Mashina):
#     def __init__ (self, nomi, narxi, mashina_razmeri, kg, yuk, yoqilgi):
#         super().__init__ (nomi, narxi, mashina_razmeri)
#         self.kg = kg
#         self.yuk = yuk
#         self.yoqilgi = yoqilgi

#     def get_about(self):
#         return f"{self.get_info()} \nQancha yuk ko'tara oladi: {self.kg} \nYuk turi: {self.yuk} \nYoqilgisi: {self.yoqilgi}"
    
# mashina1 = Yuk_Mashina("DongFeng D53", "18.500$", "O'rtacha", "3 tonna", "Suyuk, Qattiq", "Benzin, Gaz-Benzin(Metan)")
# print(mashina1.get_about())




# №11
# class Uchuvchi:
#     def __init__ (self, ism, familiya, yosh):
#           self.ism = ism
#           self.familiya = familiya 
#           self.yosh = yosh

#     def get_info(self):
#      return f"Uchuvchu ismi: {self.ism} \nFamiliyasi: {self.familiya} \nYoshi: {self.yosh}"
    
# class HarbiyUchuvchi(Uchuvchi):
#     def __init__ (self, ism, familiya, yosh, pasport_seriyasi, ish_joyi):
#         super().__init__ (ism, familiya, yosh)
#         self.pasport_seriyasi = pasport_seriyasi 
#         self.ish_joyi = ish_joyi 

#     def get_about(self):
#         return f"{self.get_info()} \nPasport seriyasi: {self.pasport_seriyasi} \nIsh joyi: {self.ish_joyi}"

# uchuvchi1 = HarbiyUchuvchi("Islom", "Abdullyev", "29", "125698745632", "TSHHK")
# print(uchuvchi1.get_about())



# №12
# class Kitob:
#     def __init__ (self, nom, muallif, yil):
#         self.nom = nom
#         self.muallif = muallif
#         self.yil = yil

#     def get(self):
#         return f"Kitob nomi: {self.nom} \nMuallif: {self.muallif} \nChiqqan yil: {self.yil}"

# class Darslik(Kitob):
#     def __init__ (self, nom, muallif, yil, fan, sinf):
#         super().__init__ (nom, muallif, yil)
#         self.fan = fan 
#         self.sinf = sinf
#     def info(self):
#         return f"{self.get()} \nFan o'qituvchisi: {self.fan} \nSinf: {self.sinf}"

# kitob1 = Darslik("Rus tili", "Sherzod", "2025", "Munisa Shermatovna", "8 B")
# kitob2 = Darslik("Adabiyot", "Sapargul", "2025", "Munisa Shermatovna", "8 B")
# print(kitob1.info())
# print(kitob2.info())



# №13
# class Hayvon:
#     def __init__ (self, nom, ovqat):
#         self.nom = nom
#         self.ovqat = ovqat

#     def get(self):
#         return f"Hayvon: {self.nom} \nOvqati: {self.ovqat}"

# class It(Hayvon):
#     def __init__ (self, nom, ovqat, ovoz):
#         super().__init__(nom, ovqat)
#         self.ovoz = ovoz

#     def info(self):
#         return f"{self.get()} \nOvoz: {self.ovoz}"

# it = It("It", "O'zing bil", "Gov-gov")

# class Mushuk(Hayvon):
#     def __init__ (self, nom, ovqat, ovoz, jinsi):
#         super().__init__ (nom, ovqat)
#         self.ovoz = ovoz
#         self.jinsi = jinsi

#     def get_info(self):
#         return f"{self.get()} \nOvoz: {self.ovoz} \nJinsi: {self.jinsi}"

# cat = Mushuk("Mushuk", "O'zing bil", "Myau-myau", "Erkak")
# print(cat.get_info())
# print(it.info())




# №14
# class Qurilma:
#     def __init__ (self, nom, processor, xotira):
#         self.nom = nom
#         self.processor = processor
#         self.xotira = xotira 

#     def get(self):
#         return f"Gadjet nomi: {self.nom} \nProcessori: {self.processor} \nXotirasi: {self.xotira}"

# class Telefon(Qurilma):
#     def __init__ (self, nom, processor, xotira, ekran_razmer):
#         super().__init__(nom, processor, xotira)
#         self.ekran_razmer = ekran_razmer

#     def get_info(self):
#         return f"{self.get()} \nEkran razmeri: {self.ekran_razmer}"

# telefon = Telefon("Iphone 17 Air", "A21 Bionic Air", "512 GB", "6.4 duym")
# print(telefon.get_info())


# №15
# class Kompaniya:
#     def __init__ (self, nom, ism, familiya):
#         self.nom = nom
#         self.ism = ism
#         self.familiya = familiya

#     def get_info(self):
#         return f"Kompaniya nomi: {self.nom} \nIshchilar: \nIsm: {self.ism} \nFamiliya: {self.familiya}"

# class Ishchi(Kompaniya):
#     def __init__(self, nom, ism, familiya, yil):
#         super().__init__(nom, ism, familiya)
#         self.yil = yil
    
#     def get(self):
#         return f"{self.get_info()} \nTug'ilgan yil: {self.yil}"
    
# ishchi = Ishchi("Mac", "Go'zal", "Yarasheva", "10.05.2004")
# print(ishchi.get())

# №16
# class Maktab: 
#     def __init__ (self, maktab_nomi, direktori, sinflar):
#         self.maktab_nomi = maktab_nomi 
#         self.direktori = direktori
#         self.sinflar = sinflar 

#     def get_info(self):
#         return f"Maktab nomi: {self.maktab_nomi} \nDirektor: {self.direktori} \nSinf: {self.sinflar}"
    
# class Oqtuvchi(Maktab):
#     def __init__(self, maktab_nomi, direktori, sinflar, oqtuvchi_ismi, familiyasi, yoshi):
#         super().__init__(maktab_nomi, direktori, sinflar)
#         self.oqtuvchi_ismi = oqtuvchi_ismi
#         self.familiyasi = familiyasi 
#         self.yoshi = yoshi 

#     def get(self):
#         return f"{self.get_info()} \nOqtuvchi ismi: {self.oqtuvchi_ismi} \nFamiliyasi: {self.familiyasi} \nYoshi: {self.yoshi}"

# oqtuvchi = Oqtuvchi("2 son Sezov", "Masharipov Masharip Matkarimovich", "8 Б", "Munisa", "Ahmedova", "26")
# print(oqtuvchi.get())


# №17
# class Transport:
#     def __init__ (self, nom, dvigatel, tezlik):
#         self.nom = nom 
#         self.dvigatel = dvigatel
#         self.tezlik = tezlik

#     def get_info(self):
#         return f"Transport nomi: {self.nom} \nDvigateli: {self.dvigatel} \nTezlik: {self.tezlik}"
    
# class Avtobus(Transport):
#     def __init__(self, nom, dvigatel, tezlik, yonalishi):
#         super().__init__(nom, dvigatel, tezlik)
#         self.yonalishi = yonalishi 
    
#     def get(self):
#         return f"{self.get_info()} \nYonalishi: {self.yonalishi}"
    
# class Poyezd(Transport):
#     def __init__(self, nom, dvigatel, tezlik, vagon_soni, chipta_narxi):
#         super().__init__(nom, dvigatel, tezlik)
#         self.vagon_soni = vagon_soni
#         self.chipta_narxi = chipta_narxi

#     def info(self):
#         return f"{self.get_info()} \nVagon_soni: {self.vagon_soni} \nChipta narxi: {self.chipta_narxi}"

# avtobus = Avtobus("Isuzu", "dizel", "120km/h", "Urganch -> Toshkent")
# poyezd = Poyezd("Afrosiyob", "Elektr", "250km/h", "11", "400000")
# print(avtobus.get())
# print(poyezd.info())



# №18
# class Shaxs:
#     def __init__ (self, ism, familiya, yosh):
#         self.ism = ism 
#         self.familiya = familiya 
#         self.yosh = yosh

#     def get_info(self):
#         return f"Ism: {self.ism} \nFamiliya: {self.familiya} \nYosh: {self.yosh}"

# class Talaba(Shaxs):
#     def __init__(self, ism, familiya, yosh, qurs):
#         super().__init__(ism, familiya, yosh)
#         self.qurs = qurs

#     def get(self):
#         return f"Talaba: \n{self.get_info()} \nQurs: {self.qurs}"
    
# class Oqituvchi(Shaxs):
#     def __init__(self, ism, familiya, yosh, fan, staj):
#         super().__init__(ism, familiya, yosh)
#         self.fan = fan
#         self.staj = staj

#     def info(self):
#         return f"Oqituvchi: {self.get_info()} \nFan: {self.fan} \nStaj: {self.staj}"

# talaba1 = Talaba("Dinara", "Aniyazova", "20", "1")
# oqituvchi1 = Oqituvchi("Roza", "Fayzullayeva", "35", "Rus tili", "10")
# print(talaba1.get())
# print(oqituvchi1.info())



# №19
# class Mahsulot:
#     def __init__(self, nom, narx):
#         self.nom = nom 
#         self.narx = narx

#     def get_info(self):
#         return f"Nom: {self.nom} \nNarxi: {self.narx}"
    
# class Meva(Mahsulot):
#     def __init__(self, nom, narx, chegirma, yaroqlilik_muddati):
#         super().__init__(nom, narx)
#         self.chegirma = chegirma 
#         self.yaroqlilik_muddati = yaroqlilik_muddati

#     def get(self):
#         return f"{self.get_info()} \nChegirma: {self.chegirma} \nYaroqlilik muddati: {self.yaroqlilik_muddati}"

# meva1 = Meva("Banan", "22000", "3%", "25.11.2025")
# print(meva1.get())



# №20
# class Bino:
#     def __init__(self, nomi, qavat):
#         self.nomi = nomi
#         self.qavat = qavat

#     def get_info(self):
#         return f"Bino nomi: {self.nomi} \nQavatlar soni: {self.qavat}"

# class Uy(Bino):
#     def __init__(self, nomi, qavat, xonalar_soni):
#         super().__init__(nomi, qavat)
#         self.xonalar_soni = xonalar_soni

#     def get(self):
#         return f"{self.get_info()} \nXonalar soni: {self.xonalar_soni}"

# uy1 = Uy("Plaza", "2", "6")
# print(uy1.get())




# №21
# class Hayvon:
#     def __init__(self, nom):
#         self.nom = nom

#     def info(self):
#         return f"Hayvon nomi: {self.nom}"


# class It(Hayvon):
#     def __init__(self, nom, turi):
#         super().__init__(nom)
#         self.turi = turi

#     def get_info(self):
#         return f"{self.info()} \nTuri: {self.turi}"
    
# it1 = It("It", "Ovcharka")
# print(it1.get_info())





# №22
# class Kitob:
#     def __init__(self, nom, muallif):
#         self.nom = nom
#         self.muallif = muallif

#     def get_info(self):
#         return f"Kitob: {self.nom} \nMuallif: {self.muallif}"


# class ElektronKitob(Kitob):
#     def __init__(self, nom, muallif, betlar_soni):
#         super().__init__(nom, muallif)
#         self.betlar_soni = betlar_soni

#     def get(self):
#         return f"{self.get_info()} \nBetlar soni: {self.betlar_soni}"
    
# kitob1 = ElektronKitob("Бедная Лиза", "Николай Михайлович Карамзин", "224")
# print(kitob1.get())




# №23
# class Mashina:
#     def __init__(self, nom, narx):
#         self.nom = nom
#         self.narx = narx

#     def get_info(self):
#         return f"Mashina: {self.nom} \nNarxi: {self.narx}"


# class ElektroAvto(Mashina):
#     def __init__(self, nom, narx, batareya):
#         super().__init__(nom, narx)
#         self.batareya = batareya

#     def get(self):
#         return f"{self.get_info()} \nBatareya quvvati: {self.batareya}"

# mashina = ElektroAvto("Tesla Model 3", "35000$", "82 kWh")
# print(mashina.get())




# №24
# class Dokon:
#     def __init__(self,hodim_ismi,ish_kuni):
#         self.hodim = hodim_ismi
#         self.maosh = 100000
#         self.kun_soni = ish_kuni

#     def hisobla(self):
#         return f"Dokonda ishlovchi {self.hodim} ning oylik maoshi {self.maosh*self.kun_soni}"

# class Magnit(Dokon):
#     def __init__(self, hodim_ismi, ish_kuni,smenasi):
#         super().__init__(hodim_ismi, ish_kuni)
#         self.smena = smenasi

#     def hisobla(self):
#         # return super().hisobla()
#         if self.smena == "kunduzi":
#             return super().hisobla()
#         elif self.smena == "kechasi":
#             return f"Dokonda ishlovchi {self.hodim} ning oylik maoshi {120000*self.kun_soni}"

# class SuperMarket(Dokon):
#     def __init__(self, hodim_ismi, ish_kuni, savdo):
#         super().__init__(hodim_ismi, ish_kuni)
#         self.savdo = savdo
#         self.bonus  = 0.01

         

#     def info(self):
#         jami = self.hisobla() * self.bonus()
#         return f"{self.hisobla()} Bonus: {jami}"


# # aziza = Magnit("Aziza" , 25, "kechasi")
# # print(aziza.hisobla())
# aziza = SuperMarket("Aziza" , 25, "2500000")
# print(aziza.info())





# №25