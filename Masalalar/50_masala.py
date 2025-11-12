# class Talaba:
#     def __init__(self, ism, familiya, kursi, yoshi):
#         self.ism = ism
#         self.familiya = familiya
#         self.kursi = kursi
#         self.yoshi = yoshi
#     def get_info(self):
#         return f"{self.familiya} {self.ism}: \n{self.kursi}-kursda o'qiydi {self.yoshi}-yoshda"
    
# class Maktab:
#     def __init__ (self, maktab_nomi):
#         self.maktab_nomi = maktab_nomi
#         self.talabalar_soni = 0
#         self.talabalar = []
#     def add_student(self, ism, familiya, kursi, yoshi):
#         talaba = Talaba(ism, familiya, kursi, yoshi)
#         self.talabalar.append(talaba)
#         self.talabalar_soni += 1
#     def get_about_students(self):
#         student = "\n".join([talaba.get_info() for talaba in self.talabalar])
#         return f"{self.maktab_nomi} maktabida {self.talabalar_soni} ta talaba bor: \n{student}"
    

# maktab1 = Maktab("2 son")
# talaba1 = maktab1.add_student("Fayzullayeva", "Roza", 8, 15)
# talaba1 = maktab1.add_student("Aniyazova", "Dinara", 8, 15)
# talaba1 = maktab1.add_student("Saparbayeva", "Oygul", 8, 15)
# talaba1 = maktab1.add_student("Masharipova", "Guli", 8, 15)

# print(maktab1.get_about_students())




# class Mashina:
#     def __init__(self, model, rang, yili):
#         self.model = model
#         self.rang = rang
#         self.yili = yili
#     def get_info(self):
#         return f"{self.model} {self.rang} {self.yili}"
    

# class Avtosalon:
#     def __init__(self, salon_nomi):
#         self.salon_nomi = salon_nomi
#         self.mashinalar_soni = 0
#         self.mashinalar = []

#     def add_car(self, model, rang, yili):
#         mashina = Mashina(model, rang, yili)
#         self.mashinalar.append(mashina)
#         self.mashinalar_soni += 1

#     def get_about_cars(self):
#         cars = "\n".join([mashina.get_info() for mashina in self.mashinalar])
#         return f"{self.salon_nomi} salonida {self.mashinalar_soni} ta mashina bor: \n{cars}"
    
# avtosalon1 = Avtosalon("AutoLux")
# mashina1 = avtosalon1.add_car("Toyota Camry", "Oq", 2020)
# mashina2 = avtosalon1.add_car("BMW X5", "Qora", 2021)
# mashina3 = avtosalon1.add_car("Audi A6", "Kulrang", 2019)
# mashina4 = avtosalon1.add_car("Mercedes-Benz C-Class", "Kumush", 2022)
# mashina5 = avtosalon1.add_car("Honda Accord", "Qizil", 2020)
# mashina6 = avtosalon1.add_car("Ford Explorer", "Ko'k", 2021)

# print(avtosalon1.get_about_cars())




# import math
# class Doira:
#     def __init__ (self, radius):
#         self.radius = radius
    
#     def yuza_hisobla(self):
#         S = math.pi * math.pow(self.radius,2)
#         return f"{self.radius} li doira yuzasi {S} ga teng"
#     def uzunlik_hisobla(self):
#         L = 2 * math.pi * self.radius
#         return f"{self.radius} li doira uzunligi {L} ga teng"

# doira = Doira(10)
# print(doira.yuza_hisobla(), doira.uzunlik_hisobla())




# class Hisoblash:
#     def __init__(self, son1, son2):
#         self.son1 = son1
#         self.son2 = son2
#     def qoshish(self):
#         return f"{self.son1} + {self.son2} = {self.son1 + self.son2}"
#     def ayirish(self):
#         return f"{self.son1} - {self.son2} = {self.son1 - self.son2}"
#     def kopaytirish(self):
#         return f"{self.son1} * {self.son2} = {self.son1 * self.son2}"
#     def bolish(self):
#         return f"{self.son1} / {self.son2} = {self.son1 / self.son2}"
    
# sonlar = Hisoblash(100,12)
# print(sonlar.ayirish(),sonlar.qoshish())



# class Talaba:
#     def __init__ (self, ism, kursi, baho):
#         self.ism = ism
#         self.kursi = kursi
#         self.baho = baho

#     def bahoni_ozgartir(self, yangi_baho):
#         self.yangi_baho = yangi_baho
#         self.baho = self.yangi_baho
#         if self.baho == self.yangi_baho:
#             return f"Yangi baho eski baho bilan bir xil"
#         elif  self.yangi_baho == False:
#             return "Baho yangilandi"
    
    
#     def get_info(self):
#         return f"Sizni baho  {self.baho} "

# talaba = Talaba("Ro'za",3,4)
# print(talaba.bahoni_ozgartir(2))
# print(talaba.get_info())


# class Ishchi:
#     def __init__ (self, ism, maoshi):
#         self.ism = ism
#         self.maoshi = maoshi

#     def get_info(self):
#         return f"{self.ism} , {self.maoshi}"
    
# class Maosh:
#     def __init__ (self, ism, maoshi):
#         self.ism = ism
#         self.maoshi = maoshi
#         self.ishchilar = []
#     def add_ishchi(self, ism, maoshi):
        
#         ishchi = Ishchi(ism, maoshi)
#         self.ishchilar.append(ishchi)

# 7.	Ishchi class yarating va uning oyligini hisoblovchi method yozing.


# class Ishchi:
#     def __init__ (self, ism, maoshi,ish_soati,smenasi):
#         self.ism = ism
#         self.maoshi = maoshi
#         self.ish_soati = ish_soati
#         self.smenasi = smenasi
#     def get_info(self):
#         return f"{self.ism}, {self.maoshi}"

#     def oylik_hisobla(self):

#         return f"{self.ism} {self.maoshi * 15}"
    

# class Maosh:
#     def __init__ (self, company_name):
#         self.company_name = company_name
#         self.ishchilar_soni = 0
#         self.ishchilar = []
#     def add_ishchi(self, ism, maoshi):
#         ishchi = Ishchi(ism, maoshi)
#         self.ishchilar.append(ishchi)
#         self.ishchilar_soni += 1

#     def get_about_workers(self):
#         workers = "\n".join([ishchi.get_info() for ishchi in self.ishchilar])
#         return f"{self.company_name} kompaniyasida ishlaydigan ishchilar soni {self.ishchilar_soni} va ularning maoshi: {workers}"

# company = Maosh("Technic")
# ishchi1 = company.add_ishchi("Roza", 500)
# ishchi2 = company.add_ishchi("Dinara", 450)
# ishchi3 = company.add_ishchi("Oygul", 480)

# print(company.get_about_workers())




# class Student:
#     def __init__ (self, ism, yosh, baho):
#         self.ism = ism
#         self.yosh = yosh
#         self.baho = baho

#     def get_info(self):
#         return f"{self.ism}, {self.yosh}, {self.baho}"
    
# class Get_student:
#     def __init__ (self, school_name):
#         self.school_name = school_name
#         self.studentlar = []

#     def add_students(self, ism, yosh, baho):
#         student = Student(ism, yosh, baho)
#         self.studentlar.append(student)
#     def get_about(self):
#         student = "\n".join([student.get_info() for student in self.studentlar])
#         return f"{self.school_name} maktabidagi studentlar haqida ma'lumotlar: \n{student}"
    
# school = Get_student("2-son")
# student1 = school.add_students("Roza", 15, 10)
# student2 = school.add_students("Dinara", 15, 9)
# student3 = school.add_students("Oygul", 15, 8)

# print(school.get_about())



# class Avto:
#     def __init__ (self, model, yil, rang):
#         self.model = model
#         self.yil = yil
#         self.rang = rang
#     def get_info(self):
#         return f"{self.model}, {self.yil}, {self.rang}"

# class Avtosalon:
#     def __init__ (self, salon_nomi):
#         self.salon_nomi = salon_nomi
#         self.mashinalar = []
#         self.mashinalar_soni = 0
#     def add_car(self, model, yil, rang):
#         avto = Avto(model, yil, rang)
#         self.mashinalar.append(avto)
#         self.mashinalar_soni += 1
#     def get_about_cars(self):
#             cars = "\n".join([avto.get_info() for avto in self.mashinalar])
#             return f"{self.salon_nomi} salonida {self.mashinalar_soni} ta mashina bor:\n{cars}"


# salon = Avtosalon("Auto")
# car1 = salon.add_car("Malibu 2  Turbo", 2020, "Oq")
# car2 = salon.add_car("Gentra", 2021, "Qora")

# print(salon.get_about_cars())



# class BankHisob:
#     def __init__ (self, balans):
#         self.balans = balans

#     def pul_qoshish(self, summa):
#         self.summa = summa
#         self.balans += self.summa
#         return f"Hisobingizga {self.summa} so'm qo'shildi. Yangi balans: {self.balans} so'm."
    
#     def pul_olish(self, summa):
#         self.summa = summa
#         if self.summa > self.balans:
#             return "Hisobingizda yetarli mablag' mavjud emas."
#         else:
#             self.balans -= self.summa
#             return f"Hisobingizdan {self.summa} so'm olindi. Endi sizning balansingizda {self.balans} so'm qoldi."
        
#     def get_balans(self):
#         return f"Hozirgi balansingiz: {self.balans} so'm."
        
# bank_hisob = BankHisob(10000000)
# print(bank_hisob.pul_qoshish(500000))
# print(bank_hisob.pul_olish(2000))
# print(bank_hisob.pul_olish(120000000))
# print(bank_hisob.get_balans())



# class Maxsulot:
#     def __init__ (self, nomi, narxi):
#         self.nomi = nomi
#         self.narxi = narxi
#     def get_info(self):
#         return f"{self.nomi}, {self.narxi} so'm"

# class Dokon:
#     def __init__ (self, dokon_nomi):
#         self.dokon_nomi = dokon_nomi
#         self.maxsulotlar = []
#         self.maxsulotlar_soni = 0
#     def add_maxsulot(self, nomi, narxi):
#         maxsulot = Maxsulot(nomi, narxi)
#         self.maxsulotlar.append(maxsulot)
#         self.maxsulotlar_soni += 1
#     def get_about_maxsulotlar(self):
#         products = "\n".join([maxsulot.get_info() for maxsulot in self.maxsulotlar])
#         return f"{self.dokon_nomi} do'konida {self.maxsulotlar_soni} ta maxsulot bor:\n{products}"
    
# dokon = Dokon("MAGNIT")
# maxsulot1 = dokon.add_maxsulot("Olma", 14000)
# maxsulot2 = dokon.add_maxsulot("Sut", 12500)
# maxsulot3 = dokon.add_maxsulot("Non", 3000)
# maxsulot4 = dokon.add_maxsulot("Non", 6000)

# print(dokon.get_about_maxsulotlar())



# class Company:
#     def __init__ (self, company_name):
#         self.company_name = company_name
#         self.workers = []
#         self.workers_soni = 0
#     def add_workers(self, ism, maoshi):
#         worker = {"ism": ism, "maoshi": maoshi}
#         self.workers.append(worker)
#         self.workers_soni += 1
#     def get_about_workers(self):
#         workers_info = "\n".join([f"{worker['ism']}, {worker['maoshi']} so'm" for worker in self.workers])
#         return f"{self.company_name} kompaniyasida {self.workers_soni} ta ishchi bor:\n{workers_info}"
    
# company = Company("Technology")
# worker1 = company.add_workers("Roza", 100000000)
# worker2 = company.add_workers("Dinara", 45000000)
# worker3 = company.add_workers("Oygul", 48000000)
# worker4 = company.add_workers("Kumush", 520000)
# worker5 = company.add_workers("Baxoroy", 4700000)
# worker6 = company.add_workers("Moxinur", 5300000)
# worker7 = company.add_workers("Sabina", 6000000)
# worker8 = company.add_workers("Marjona", 7200000)
# worker9 = company.add_workers("Medina", 8100000)
# worker10 = company.add_workers("Umida", 9100000)

# print(company.get_about_workers())






# class Mashina:
#     def __init__ (self, model, tezlik):
#         self.model = model
#         self.tezlik = tezlik
#     def get_info(self):
#         return f"{self.model}, {self.tezlik}"
    
# class Avtosalon:
#     def __init__ (self, salon_nomi):
#         self.salon_nomi = salon_nomi
#         self.mashinalar = []
#         self.mashinalar_soni = 0
#     def add_car(self, model, tezlik):
#         mashina = Mashina(model, tezlik)
#         self.mashinalar.append(mashina)
#         self.mashinalar_soni += 1

#     def tezlik_oshirish(self, model, oshirish_miqdori):
#         for mashina in self.mashinalar:
#             if mashina.model == model:
#                 mashina.tezlik += oshirish_miqdori
#                 return f"{model} tezligi {oshirish_miqdori} ga oshirildi. Yangi tezlik: {mashina.tezlik}"
#         return f"{model} topilmadi."
#     def tezlik_pasaytirish(self, model, pasaytirish_miqdori):
#         for mashina in self.mashinalar:
#             if mashina.model == model:
#                 mashina.tezlik -= pasaytirish_miqdori
#                 return f"{model} tezligi {pasaytirish_miqdori} ga pasaytirildi. Yangi tezlik: {mashina.tezlik}"
#         return f"{model} topilmadi."
#     def get_about_cars(self):
#         cars = "\n".join([mashina.get_info() for mashina in self.mashinalar])
#         return f"{self.salon_nomi} salonida {self.mashinalar_soni} ta mashina bor:\n{cars}"
    
# salon = Avtosalon("Autolux")
# car1 = salon.add_car("Toyota Camry", 120)
# car2 = salon.add_car("BMW X5", 130)
# print(salon.get_about_cars())
# print(salon.tezlik_oshirish("Toyota Camry", 20))
# print(salon.tezlik_pasaytirish("BMW X5", 30))




# class Oqituvchi:
#     def __init__ (self, ism, fan, tajriba):
#         self.ism = ism
#         self.fan = fan
#         self.tajriba = tajriba
#     def get_info(self):
#         return f"{self.ism}, {self.fan}, {self.tajriba}"


# class Maktab:
#     def __init__ (self, maktab_nomi):
#         self.maktab_nomi = maktab_nomi
#         self.oqituvchilar = []
#         self.oqituvchilar_soni = 0
#     def add_teacher(self, ism, fan, tajriba):
#         oqituvchi = Oqituvchi(ism, fan, tajriba)
#         self.oqituvchilar.append(oqituvchi)
#         self.oqituvchilar_soni += 1
#     def get_about(self):
#         teachers = "\n".join([oqituvchi.get_info() for oqituvchi in self.oqituvchilar])
#         return f"{self.maktab_nomi} maktabida {self.oqituvchilar_soni} ta o'qituvchi bor:\n{teachers}"


# maktab = Maktab("2-son")
# oqituvchi1 = maktab.add_teacher("Shonazar", "Matematika", 5)
# oqituvchi2 = maktab.add_teacher("Bahrom", "Fizika", 10)
# print(maktab.get_about())










# import time

# def zaryadla():
#     telefon_zaryadi = 10
#     while True:
#         telefon_zaryadi += 1
#         time.sleep(5)
#         print ( ((100-telefon_zaryadi)*5)/60, telefon_zaryadi)
#         if telefon_zaryadi == 100:
#             print("Telefon to'liq zaryadlandi")
#             break

# zaryadla()

# import time
# class Telefon:
#     def __init__ (self, nom, brend, batareya):
#         self.nom = nom
#         self.brend = brend
#         self.batareya = batareya
#         self.telefon = []
#     def get_info(self):
#         return f"{self.nom}, {self.brend}, {self.batareya}%"
#     def add_phone(self, nom, brend, batareya):
#         telefon = Telefon(nom, brend, batareya)
#         self.telefon.append(telefon)

# def zaryadla(self):
#     telefon_zaryadi = 10
#     while True:
#         telefon_zaryadi += 1
#         time.sleep(5)
#         print(((100 - telefon_zaryadi) * 5) / 60, telefon_zaryadi)
#         if telefon_zaryadi == 100:
#             break

# telefon = Telefon("Iphone 12", "Apple", 10)
# zaryadla(15)





# class Oquvchi:
#     def __init__ (self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh
#     def get_info(self):
#         return f"{self.ism}, {self.yosh}"
    

# class Maktab:
#     def __init__ (self, maktab_nomi):
#         self.maktab_nomi = maktab_nomi
#     def add_sinf(self, sinf_nomi):
#         self.sinf_nomi = sinf_nomi
#         self.sinflar = []
#     def add_oquvchi(self, ism, yosh):
#         oquvchi = Oquvchi(ism, yosh)
#         self.sinflar.append(oquvchi)
#     def get_about_oquvchi(self):
#         oquvchilar = "\n".join([oquvchi.get_info() for oquvchi in self.sinflar])
#         return f"{self.maktab_nomi} maktabining {self.sinf_nomi} sinfida o'qiydigan o'quvchilari: \n{oquvchilar}"
    
# maktab = Maktab("2-son")
# sinf = maktab.add_sinf("8-B")
# oquvchi1 = maktab.add_oquvchi("Roza", 15)
# oquvchi2 = maktab.add_oquvchi("Dinara", 15)
# oquvchi3 = maktab.add_oquvchi("Oygul", 15)
# print(maktab.get_about_oquvchi())





# class Shaxs:
#     def __init__ (self, ism, yosh):
#         self.ism = ism
#         self.yosh = yosh
#     def get_info(self):
#         return f"{self.ism}, {self.yosh}"

# class Shaxs1:
#     def __init__ (self, kompaniya_nomi):
#         self.kompaniya_nomi = kompaniya_nomi
#         self.xodimlar = []
#         self.xodimlar_soni = 0
#     def add_xodim(self, ism, yosh):
#         shaxs = Shaxs(ism, yosh)
#         self.xodimlar.append(shaxs)
#         self.xodimlar_soni += 1
#     def get_about_xodimlar(self):
#         xodimlar = "\n".join([shaxs.get_info() for shaxs in self.xodimlar])
#         return f"{self.kompaniya_nomi} kompaniyasida {self.xodimlar_soni} ta xodim bor: \n{xodimlar}"

# kompaniya = Shaxs1("Techonology")
# xodim1 = kompaniya.add_xodim("Roza", 20)
# xodim2 = kompaniya.add_xodim("Dinara", 24)
# xodim3 = kompaniya.add_xodim("Oygul", 26)
# print(kompaniya.get_about_xodimlar())



# class Sinf:
#     def __init__ (self, sinf_nomi):
#         self.sinf_nomi = sinf_nomi
        
#     def get_info(self):
#         return f"{self.sinf_nomi}"
    
# class Maktab:
#     def __init__ (self, maktab_nomi):
#         self.maktab_nomi = maktab_nomi
#         self.sinflar_soni = 0
#         self.sinflar = []
#     def add_sinf(self, sinf_nomi):
#         sinf = Sinf(sinf_nomi)
#         self.sinflar.append(sinf)
#         self.sinflar_soni += 1

#     def get_about_classes(self):
#         classes = "\n".join([sinf.get_info() for sinf in self.sinflar])
#         return f"{self.maktab_nomi} maktabida {self.sinflar_soni} ta sinf bor: \n{classes}"

# maktab =  Maktab("2-son")
# sinf1 = maktab.add_sinf("8-A")
# sinf2 = maktab.add_sinf("8-B")
# sinf3 = maktab.add_sinf("8-D")
# sinf4 = maktab.add_sinf("8-E")
# sinf5 = maktab.add_sinf("8-F")

# print(maktab.get_about_classes())





# class Kitob:
#     def __init__ (self, nom, muallif, sahifa_soni):
#         self.nom = nom
#         self.muallif = muallif
#         self.sahifa_soni = sahifa_soni

#     def get_info(self):
#         return f"{self.nom} {self.muallif} {self.sahifa_soni}"
    

# class Kutubxona:
#     def __init__ (self, kutubxona_nomi):
#         self.kutubxona_nomi = kutubxona_nomi
#         self.kitoblar = []
#     def add_book (self, nom, muallif, sahifa_soni):
#         kitob = Kitob(nom, muallif, sahifa_soni)
#         self.kitoblar.append(kitob)
#     def get_about(self):
#         kitob = "\n".join ([kitob.get_info() for kitob in self.kitoblar])
#         return f"{self.kutubxona_nomi} kutubxonasidagi kitoblar: \n {kitob}"
    
# kutubxona = Kutubxona("Echoverse")
# kutubxona.add_book("Капитанская дочка", "Александр Сергеевич Пушкин", "183")
# print(kutubxona.get_about())




# class Kitob:
#     def __init__(self, kitob_nomi):
#         self.kitob_nomi = kitob_nomi

#     def get_info(self):
#         return f"{self.kitob_nomi}"


# class Kutubxona:
#     def __init__(self, kutubxona_nomi):
#         self.kutubxona_nomi = kutubxona_nomi
#         self.kitoblar_soni = 0
#         self.kitoblar = []

#     def add_book(self, kitob_nomi):
#         kitob = Kitob(kitob_nomi)
#         self.kitoblar.append(kitob)
#         self.kitoblar_soni += 1
#     def get_about(self):
#         kitob = "\n".join ([kitob.get_info() for kitob in self.kitoblar])
#         return f"{self.kutubxona_nomi} kutubxonasida {self.kitoblar_soni}ta kitob bor: \n{kitob}"


# kutubxona = Kutubxona("Echoverse")
# kitob1 = kutubxona.add_book("Капитанская дочка")
# kitob2 = kutubxona.add_book("Евгений Онегин")
# kitob3 = kutubxona.add_book("Бедная Лиза")
# kitob4 = kutubxona.add_book("Война и мир")
# kitob5 = kutubxona.add_book("Недоросоль")
# print(kutubxona.get_about())





# class Mahsulot:
#     def __init__ (self, product_name, narxi):
#         self.product_name = product_name
#         self.narxi = narxi

#     def get_info(self):
#         return f"{self.product_name}, {self.narxi}"


# class Dokon:
#     def __init__ (self, dokon_nomi):
#         self.dokon_nomi = dokon_nomi
#         self.mahsulotlar = []
#     def add_product(self, product_name, narxi):
#         mahsulot = Mahsulot(product_name, narxi)
#         self.mahsulotlar.append(mahsulot)
#     def get_about(self):
#         mahsulot = "\n".join ([mahsulot.get_info() for mahsulot in self.mahsulotlar])
#         return f"{self.dokon_nomi} dokonidagi mahsulotlar: \n{mahsulot}"
    

# dokon = Dokon("MAGNIT")
# product1 = dokon.add_product("Sut", "14000")
# product2 = dokon.add_product("Fuse tea", "7000")

# print(dokon.get_about())



# class Xonalar:
#     def __init__ (self, xonalar):
#         self.xonalar = xonalar
    
#     def get_info(self):
#         return f"{self.xonalar}"
    
# class Uy:
#     def __init__ (self, manzil):
#         self.manzil = manzil
#         self.xonalar_soni = 0
#         self.xonalar = []
#     def add_xona(self, xonalar):
#         xona = Xonalar(xonalar)
#         self.xonalar.append(xona)
#         self.xonalar_soni += 1
    
#     def get_about(self):
#         xona = "\n".join ([xona.get_info() for xona in self.xonalar])
#         return f"{self.manzil} uy: \n{xona} \nxonalar soni {self.xonalar_soni}"

# uy = Uy("Saxovat mahallasi, Chilonzor ko'chasi, 21")
# uy.add_xona("Xojatxona")
# uy.add_xona("Oshxona")
# print(uy.get_about())






# class Sportchi:
#     def __init__ (self, ism, sport_turi, natija):
#         self.ism = ism
#         self.sport_turi = sport_turi
#         self.natija = natija
#         self.sportchilar = []

#     def get_info(self):
#         return f"{self.ism}, {self.sport_turi}, {self.natija}"
    
#     def add_sportchi(self, ism, sport_turi, natija):
#         sportchi = Sportchi(ism, sport_turi, natija)
#         self.sportchilar.append(sportchi)

#     def get_about (self):
#          return f"{self.ism}, {self.sport_turi}, {self.natija}"

# sportchi = Sportchi("Abduvaid", "Boks", "Chala Boksyor")
# print(sportchi.get_about())






# class Ishchi:
#     def __init__ (self, ism, familiya, yosh):
#         self.ism = ism
#         self.familiya = familiya
#         self.yosh = yosh

#     def get_info(self):
#         return f"{self.ism}, {self.familiya}, {self.yosh}"

# class Kompaniya:
#     def __init__ (self, company_name):
#         self.company_name = company_name
#         self.ishchilar_soni = 0
#         self.ishchilar = []

#     def add_worker(self, ism, familiya, yosh):
#         ishchi = Ishchi(ism, familiya, yosh)
#         self.ishchilar.append(ishchi)
#         self.ishchilar_soni += 1 

#     def get_about(self):
#         ishchi = "\n".join ([ishchi.get_info() for ishchi in self.ishchilar])
#         return f"{self.company_name} kompaniyasida {self.ishchilar_soni}ta ishchi bor: \n{ishchi}"


# company = Kompaniya("Echoverse")
# ishchi1 = company.add_worker("Roza", "Fayzullayeva", "15")

# print(company.get_about())




# class Kino:
#     def __init__ (self, nom, janr, davomiylik):
#         self.nom = nom
#         self.janr = janr
#         self.davomiylik = davomiylik

#     def get_info(self):
#         return f"{self.nom}, {self.janr}, {self.davomiylik}"


# class KinoTeatr:
#     def __init__ (self, kinoteatr_nomi):
#         self.kinoteatr_nomi = kinoteatr_nomi
#         self.kinolar = []

#     def add_films(self, nom, janr, davomiylik):
#         film = Kino(nom, janr, davomiylik)
#         self.kinolar.append(film)

#     def get_about (self):
#         film = "\n".join ([film.get_info() for film in self.kinolar])
#         return f"{self.kinoteatr_nomi} kinoteatridagi kinolar: \n{film}"

# kinoteatr = KinoTeatr("Echo")
# kinoteatr.add_films("Minecraft", "Приключенческий", "1 ч 41 м")
# print(kinoteatr.get_about())




# class Fakultet:
#     def __init__ (self, fakultet):
#         self.fakultet_soni = fakultet

#     def get_info(self):
#         return f"{self.fakultet_soni}"

# class Universitet:
#     def __init__ (self, universitet_nomi):
#         self.universitet_nomi = universitet_nomi
#         self.fakultetlar = []

#     def add_fakultet(self, fakultet):
#         fakultet = Fakultet(fakultet)
#         self.fakultetlar.append(fakultet)

#     def get_about(self):
#         fakultet = "\n".join ([fakultet.get_info() for fakultet in self.fakultetlar])
#         return f"{self.universitet_nomi} universitetidagi fakultetlar: \n{fakultet}"
        
        
        
# universitet = Universitet("Echo")
# universitet.add_fakultet("1")
# universitet.add_fakultet("2")
# universitet.add_fakultet("3")
# universitet.add_fakultet("4")
# universitet.add_fakultet("5")
# print(universitet.get_about())



# class Avto:
#     def __init__ (self, model, yil, rang):
#         self.model = model
#         self.yil = yil
#         self.rang = rang
#     def get_info(self):
#         return f"{self.model}, {self.yil}, {self.rang}"

# class Avtosalon:
#     def __init__ (self, salon_nomi):
#         self.salon_nomi = salon_nomi
#         self.mashinalar = []
#         self.mashinalar_soni = 0
#     def add_car(self, model, yil, rang):
#         avto = Avto(model, yil, rang)
#         self.mashinalar.append(avto)
#         self.mashinalar_soni += 1
#     def get_about_cars(self):
#             cars = "\n".join([avto.get_info() for avto in self.mashinalar])
#             return f"{self.salon_nomi} salonida {self.mashinalar_soni} ta mashina bor:\n{cars}"


# salon = Avtosalon("Auto")
# car1 = salon.add_car("Malibu 2  Turbo", 2020, "Oq")
# car2 = salon.add_car("Gentra", 2021, "Qora")

# print(salon.get_about_cars())



# class Shifokor:
#     def __init__ (self, ism, familiya, staj):
#         self.ism = ism
#         self.familiya = familiya
#         self.staj = staj

#     def get_info(self):
#         return f"{self.ism}, {self.familiya}, {self.staj}"


# class Kasalxona:
#     def __init__ (self, kasalxona_nomi):
#         self.kasalxona_nomi = kasalxona_nomi
#         self.kasalxonalar = []
#         self.shifokorlar = []

#     def add_kasalxona(self, kasalxona_nomi):
#         kasalxona = Kasalxona(kasalxona_nomi)
#         self.kasalxonalar.append(kasalxona)

#     def add_shifokor(self, ism, familiya, staj):
#         shifokor = Shifokor(ism, familiya, staj)
#         self.shifokorlar.append(shifokor)

#     def get_about(self):
#         kasalxona = "\n".join([kasalxona.get_info() for kasalxona in self.kasalxonalar])
#         shifokor = "\n".join([shifokor.get_info() for shifokor in self.shifokorlar])
#         return f"{self.kasalxonalar_soni} ta kasalxonalar bor: {kasalxona}. {self.kasalxona_nomi} kasalxonasidagi shifokorlar: {shifokor}"


# add_kasalxona = Kasalxona("Echo")
# add_kasalxona2 = Kasalxona("Verse")
# add_kasalxona.add_shifokor("Roza", "Fayzullayeva", "15")
# add_kasalxona2.add_shifokor("Oygul", "Saparbayeva", "15")

# print(add_kasalxona.get_about())
# print(add_kasalxona2.get_about())








# class Shifokor:
#     def __init__(self, ism, familiya, staj):
#         self.ism = ism
#         self.familiya = familiya
#         self.staj = staj

#     def get_info(self):
#         return f"{self.ism} {self.familiya}, {self.staj} yil staj"


# class Kasalxona:
#     def __init__(self, kasalxona_nomi):
#         self.kasalxona_nomi = kasalxona_nomi
#         self.kasalxonalar_soni = 0
#         self.kasalxonalar = []
#         self.shifokorlar_soni = 0
#         self.shifokorlar = []

#     def add_kasalxona(self, kasalxona_nomi):
#         kasalxona = Kasalxona(kasalxona_nomi)
#         self.kasalxonalar.append(kasalxona)
#         self.kasalxonalar_soni += 1

#     def add_shifokor(self, ism, familiya, staj):
#         shifokor = Shifokor(ism, familiya, staj)   
#         self.shifokorlar.append(shifokor)
#         self.shifokorlar_soni += 1

#     def get_info(self):
#         return f"Kasalxona nomi: {self.kasalxona_nomi}, shifokorlar soni: {self.shifokorlar_soni}"

#     def get_about(self):
#         kasalxona = "\n".join([kasalxona.get_info() for kasalxona in self.kasalxonalar]) or "yo‘q"
#         shifokor = "\n".join([shifokor.get_info() for shifokor in self.shifokorlar]) or "yo‘q"
#         return (f"{self.kasalxonalar_soni} ta filial bor: {kasalxona}\n"
#                 f"{self.kasalxona_nomi} kasalxonasidagi shifokorlar:\n{shifokor}")


# kasalxona = Kasalxona("Echo")
# kasalxona2 = Kasalxona("Verse")
# kasalxona.add_shifokor("Roza", "Fayzullayeva", "15")
# kasalxona2.add_shifokor("Oygul", "Saparbayeva", "15")

# print(kasalxona.get_about())
# print()
# print(kasalxona2.get_about())




# class Oyinchi:
#     def __init__ (self, ism, level, ball):
#         self.ism = ism
#         self.level = level
#         self.ball = ball

#     def get_info(self):
#         return f"{self.ism}, {self.level}, {self.ball}"


# class Oyin:
#     def __init__ (self, oyin_nomi):
#         self.oyin_nomi = oyin_nomi
#         self.oyinchilar = []
        
#     def add_oyinchi(self, ism, level, ball):
#         oyinchi = Oyinchi(ism, level, ball)
#         self.oyinchilar.append(oyinchi)
        
#     def get_about(self):
#         oyinchi = "\n".join ([oyinchi.get_info() for oyinchi in self.oyinchilar])
#         return f"Oyin nomi: {self.oyin_nomi} \nOyinchilar: \n{oyinchi}"
    
# oyin = Oyin("Pubg Mobile")
# oyin.add_oyinchi("Roza", "50", "150")
# print(oyin.get_about())




# class Taom:
#     def __init__ (self, nom, narx, kaloriya):
#         self.nom = nom
#         self.narx = narx
#         self.kaloriya = kaloriya

#     def get_info(self):
#         return f"{self.nom}, {self.narx}, {self.kaloriya}"


# class Restoran:
#     def __init__ (self, restoran_nomi):
#         self.restoran_nomi = restoran_nomi
#         self.taomlar = []

#     def add_taom(self, nom, narx, kaloriya):
#         taom = Taom(nom, narx, kaloriya)
#         self.taomlar.append(taom)

#     def get_about(self):
#         taom = "\n".join ([taomlar.get_info() for taomlar in self.taomlar])
#         return f"{self.restoran_nomi} restoranidagi taomlar narxi va kaloriyasi: \n{taom}"

# restoran = Restoran("Tii")
# restoran.add_taom("Плов", "40000", "450-600")
# print(restoran.get_about())






# class Dastur:
#     def __init__ (self, dastur_nomi):
#         self.dastur_nomi = dastur_nomi

#     def get_info(self):
#         return f"{self.dastur_nomi}"


# class Kompyuter:
#     def __init__ (self, kompyuter_nomi):
#         self.kompyuter_nomi = kompyuter_nomi
#         self.dasturlar = []

#     def dastur_qoshish(self, dastur_nomi):
#         dastur = Dastur(dastur_nomi)
#         self.dasturlar.append(dastur)

#     def get_about(self):
#         dastur = "\n".join ([dasturlar.get_info() for dasturlar in self.dasturlar])
#         return f"{self.kompyuter_nomi} kompyuteridagi dasturlar: \n{dastur}"

# kompyuter = Kompyuter("hp")
# kompyuter.dastur_qoshish("Microsoft Word")
# kompyuter.dastur_qoshish("Excel")
# kompyuter.dastur_qoshish("Microsoft Notebook")
# kompyuter.dastur_qoshish("Google Chrome")
# kompyuter.dastur_qoshish("Calculator")
# print(kompyuter.get_about())






# class Mijoz:
#     def __init__ (self, ism, balans):
#         self.ism = ism
#         self.balans = balans
    
#     def get_info(self):
#         return f"{self.ism}, {self.balans}"


# class Bank:
#     def __init__ (self, bank_nomi):
#         self.bank_nomi = bank_nomi
#         self.mijozlar = []

#     def mijoz_qoshish(self, ism, balans):
#         mijoz = Mijoz(ism, balans)
#         self.mijozlar.append(mijoz)

#     def get_about(self):
#         mijoz = "\n".join ([mijoz.get_info() for mijoz in self.mijozlar])
#         return f"{self.bank_nomi} bankining mijozlari va ular balansi: \n{mijoz}"
    
# bank = Bank("SQB")
# bank.mijoz_qoshish("Roza", "1000000000000000000000 som")
# bank.mijoz_qoshish("Dinara", "10000000 som")
# bank.mijoz_qoshish("Oygul", "000000000000000.1 som")
# print(bank.get_about())







# def names():
#     royhat = ['Abdumajid', 'Humoyun', 'Jamshidbek', 'Salimbek', 'Nizomjon', "Ro'za"]
#     birlashtirish = "\n".join([ism for ism in royhat])
#     return birlashtirish

# print(names())




# class Fan:
#     def __init__ (self, fan):
#         self.fan = fan

#     def get_info(self):
#         return f"{self.fan}"


# class Sinf:
#     def __init__ (self, sinf):
#         self.sinf = sinf
#         self.fanlar = []
#         self.fanlar_soni = 0

#     def fan_qosh(self, fan):
#         fan = Fan(fan)
#         self.fanlar.append(fan)
#         self.fanlar_soni += 1 

#     def get_about(self):
#         fan = "\n".join ([fan.get_info() for fan in self.fanlar])
#         return f"{self.sinf} sinf fanlari: \n{fan}, \nfanlar soni: {self.fanlar_soni}"


# sinf = Sinf("8 Б")
# sinf.fan_qosh("Русский язык")
# sinf.fan_qosh("Литература")
# sinf.fan_qosh("Математика")
# sinf.fan_qosh("История Узбекистана")
# sinf.fan_qosh("Всемирная история")
# sinf.fan_qosh("Информатика и ИТ")
# sinf.fan_qosh("ОГП")
# print(sinf.get_about())





# class Fan:
#     def __init__(self, nom, oqituvchi):
#         self.nom = nom
#         self.oqituvchi = oqituvchi

#     def get_info(self):
#         return f"{self.nom}, {self.oqituvchi}"


# class Sinf:
#     def __init__ (self, sinf_nomi):
#         self.sinf_nomi = sinf_nomi
#         self.fanlar = []
        
#     def fan_qosh(self, nom, oqituvchi):
#         fan = Fan(nom, oqituvchi)
#         self.fanlar.append(fan)

#     def get_about(self):
#         fan = "\n".join ([fan.get_info() for fan in self.fanlar])
#         return f"{self.sinf_nomi} sinfining fanlari va ustozlari: \n{fan}"

# sinf = Sinf("8 Б")
# sinf.fan_qosh("Русский язык", "Муниса Шерматовна")
# sinf.fan_qosh("Литература", "Муниса Шерматовна")
# sinf.fan_qosh("История Узбекистана", "Жавлон Бахтиярович")
# sinf.fan_qosh("Всемирная история", "Жавлон Бахтиярович")
# print(sinf.get_about())






# class Talaba:
#     def __init__ (self, ism, qurs):
#         self.ism = ism
#         self.qurs = qurs

#     def get_info(self):
#         return f"{self.ism}, {self.qurs}"
    

# class Oquvchi:
#     def __init__(self, ism, qurs):
#         self.ism = ism
#         self.qurs = qurs

#     def get(self):
#         return f"{self.ism}, {self.qurs}"


# class Universitet:
#     def __init__ (self, nom):
#         self.nom = nom
#         self.talabalar = []
#         self.oquvchilar = []
#         self.talabalar_soni = 0
#         self.oquvchilar_soni = 0

#     def talaba_qosh(self, ism, qurs):
#         talaba = Talaba(ism, qurs)
#         self.talabalar.append(talaba)
#         self.talabalar_soni += 1

#     def oquvchi_qosh(self, ism, qurs):
#         oquvchi = Oquvchi(ism, qurs)
#         self.oquvchilar.append(oquvchi)
#         self.oquvchilar_soni += 1

#     def get_about_talaba(self):
#         talaba = "\n".join ([talaba.get_info() for talaba in self.talabalar])
#         return f"{self.nom} universitetidagi talabalar: \n{talaba} \ntalabalar soni - {self.talabalar_soni}"
    
#     def get_about_oquvchi(self):
#         oquvchi = "\n".join ([oquvchi.get() for oquvchi in self.oquvchilar])
#         return f"{self.nom} universitetidagi oquvchilar:\n{oquvchi} \noquvchilar soni - {self.oquvchilar_soni}"


# universitet = Universitet("IT Park University")
# universitet.talaba_qosh("Roza", "3-qurs")
# universitet.talaba_qosh("Dinara", "3-qurs")
# universitet.talaba_qosh("Guli", "3-qurs")
# universitet.oquvchi_qosh("Oygul", "1-qurs")
# universitet.oquvchi_qosh("Caroline", "1-qurs")

# print(universitet.get_about_talaba())
# print(universitet.get_about_oquvchi())








# class Ishchi:
#     def __init__ (self, ism, yosh, ishi):
#         self.ism = ism
#         self.yosh = yosh
#         self.ishi = ishi

#     def get_info(self):
#         return f"{self.ism}, {self.yosh}, {self.ishi}"


# class Mijoz:
#     def __init__ (self, ism):
#         self.ism = ism

#     def get(self):
#         return f"{self.ism}"


# class Mahsulot:
#     def __init__ (self, nom, narx):
#         self.nom = nom
#         self.narx = narx

#     def info(self):
#         return f"{self.nom}, {self.narx}"


# class Market:
#     def __init__ (self, market_nom):
#         self.market_nom = market_nom
#         self.ishchilar = []
#         self.mijozlar = []
#         self.mahsulotlar = []

#     def ishchi_qosh(self, ism, yosh, ishi):
#         ishchi = Ishchi(ism, yosh, ishi)
#         self.ishchilar.append(ishchi)

#     def mijoz_qosh(self, ism):
#         mijoz = Mijoz(ism)
#         self.mijozlar.append(mijoz)

#     def add_product(self, nom, narx):
#         product = Mahsulot(nom, narx)
#         self.mahsulotlar.append(product)


#     def get_about(self):
#         ishchi = "\n".join ([ishchi.get_info() for ishchi in self.ishchilar])
#         return f"{self.market_nom} magazinining ishchilari: \n{ishchi}"

#     def get_about_mijoz(self):
#         mijoz = "\n".join ([mijoz.get() for mijoz in self.mijozlar])
#         return f"{self.market_nom} magazinining mijozlari: \n{mijoz}"
    
#     def get_about_products(self):
#         product = "\n".join ([product.info() for product in self.mahsulotlar])
#         return f"{self.market_nom} magazinining mahsulotlari: \n{product}"


# market = Market("MAGNIT")
# market.ishchi_qosh("Umida", "29", "Menejer, Kassir")
# market.ishchi_qosh("Lola", "16", "Menejer, Kassir")
# market.ishchi_qosh("Zuhra", "40", "Supervayzer")
# market.ishchi_qosh("Dilrabo", "42", "Katta merchandiser")
# market.ishchi_qosh("Zarnigor", "31", "Merchandiser")
# market.ishchi_qosh("Nigora", "29", "Merchandiser")
# market.ishchi_qosh("Asal", "29", "Консультант косметики")
# market.add_product("Buldak", "17000")
# market.add_product("Черника", "35000")
# market.add_product("Мандарин", "17000")
# market.add_product("Молоко", "14000")
# market.add_product("Консервированный ананас", "27000")
# market.add_product("Манго", "30000")
# market.mijoz_qosh("Mehrona")
# market.mijoz_qosh("Dinara")
# market.mijoz_qosh("Zulfiya")
# market.mijoz_qosh("Norjon")
# market.mijoz_qosh("Diana")
# market.mijoz_qosh("Oygul")
# market.mijoz_qosh("Feruza")
# market.mijoz_qosh("Saadet")

# print(market.get_about())
# print(market.get_about_mijoz())
# print(market.get_about_products())









# class Spektakl:
#     def __init__ (self, nom, muallif, vaqt):
#         self.nom = nom
#         self.muallif = muallif
#         self.vaqt = vaqt

#     def get_info(self):
#         return f"{self.nom}, {self.muallif}, {self.vaqt}"


# class Teatr:
#     def __init__ (self, nom):
#         self.nom = nom
#         self.spektakllar = []

#     def spektakl_add(self, nom, muallif, vaqt):
#         spektakl = Spektakl(nom, muallif, vaqt)
#         self.spektakllar.append(spektakl)

#     def get_about(self):
#         spektakl = "\n".join ([spektakl.get_info() for spektakl in self.spektakllar])
#         return f"{self.nom} teatridagi spektakllar: \n{spektakl}"


# teatr = Teatr("Echo")
# teatr.spektakl_add("Капитанская дочка", "А.С.Пушкин", "1ч 36мин")
# teatr.spektakl_add("Фархад и Ширин", "Алишер Навои", "2ч 13мин")
# print(teatr.get_about())






# class Uy:
#     def __init__ (self, nom):
#         self.nom = nom

#     def get_info(self):
#         return f"{self.nom}"


# class Qishloq:
#     def __init__ (self, nom):
#         self.nom = nom
#         self.uylar = []

#     def add_house(self, nom):
#         uy = Uy(nom)
#         self.uylar.append(uy)

#     def get_about(self):
#         uy = "\n".join ([uy.get_info() for uy in self.uylar])
#         return f"Manzil:{self.nom}, uylar manzili: \n{uy}"


# qishloq = Qishloq("Saxovat mahallasi")
# qishloq.add_house("Chilonzor ko'chasi, 21-uy")
# print(qishloq.get_about())







# class Kitob:
#     def __init__ (self, nom, narx):
#         self.nom = nom
#         self.narx = narx

#     def get_info(self):
#         return f"{self.nom}, {self.narx}"

# class Kitob_dokoni:
