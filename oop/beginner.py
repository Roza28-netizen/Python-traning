# class Talaba:
#     def __init__(self, ism, familiya, baho):
#         self.ism = ism
#         self.familiya = familiya
#         self.baho = baho
#     def bahola(self):
#         return self.baho
#     def natija(self):
#         if self.baho == 5:
#             return "A'lo"
#         elif self.baho == 4:
#             return "Yaxshi"
#         elif self.baho == 3:
#             return "Qoniqarli"
#         else:
#                 return "Qoniqarsiz"

# talaba1 = Talaba("Ali", "Valiyev", 5)
# print(talaba1.bahola())
# print(talaba1.natija())



# class Dokon:
#     def __init__ (self, mahsulot, narxi):
#         self.nomi = mahsulot
#         self.narxi = narxi
#     def chiqar(self):
#         return self.nomi, self.narxi
# mahsulot1 = Dokon("Olma", 14000)
# print(mahsulot1.chiqar())


# class Avto:
#     def __init__ (self, yili, rangi, modeli):
#         self.yili = yili
#         self.rangi = rangi
#         self.modeli = modeli
#     def malumot(self):
#         return self.yili, self.rangi, self.modeli
# avto1 = Avto(2020, "Qora", "Malibu")
# print(avto1.malumot())

# class Kraska:
#     def __init__ (self, kraska):
#         self.kraska = kraska
#     def kraska_bormi(self):
#         if self.kraska == True:
#             return "Avtomobilda kraska bor"
#         else:
#             return "Avtomobilda kraska yo'q"
# avto2 = Kraska(True)
# print(avto2.kraska_bormi())



# royhat 
# int - intager - butun son 1 , 2 ... 100 ,,. 1000000000
# float - o'nlik
# boolean , True , False?
# str - string - matn "salom" , 'salom' , """sal
# son = True
# list

# son = 1
# son = 2

# sonlar = [10,15,13,16,18]
# indeks - qiymatlarning joylashuvi
# print(sonlar[0])

# f - string

# print(sonlar[0] ,"bu sonning qiymati " ,sonlar[1],"ga teng")
# print(f"{sonlar[0]} va {sonlar[1]} ga teng")

# class Telefon:
#     def __init__ (self, modeli, )


# class Futbolchi:
#     def __init__ (self, tep, ong, chap, oldi, orqa, pas):
#         self.tep = tep
#         self.ong = ong
#         self.chap = chap
#         self.oldi = oldi
#         self.orqa = orqa
#         self.pas = pas
#     def tepadi(self):
#         return self.tep, self.ong, self.chap, self.oldi, self.orqa, self.pas
# futbolchi1 = Futbolchi(80, 90, 70, 60, 50, 40)
# print(futbolchi1.tepadi())








# Mashina Bozor
# class Mashina :
#     def __init__(self, model, probeg, yil, rang):
#         self.model = model
#         self.probeg = probeg
#         self.yil = yil
#         self.rang = rang
    
#     def get_info(self):
#         return f"{self.model} : {self.probeg}, {self.yil}, {self.rang}"
    


# class Mashina_bozor:
#     def __init__(self, bozor):
#         self.bozor = bozor
#         self.mashina_soni = 0
#         self.avtolar = []

#     def add_car(self, model, probeg, yil, rang):
#         mashina = Mashina(model, probeg, yil, rang)
#         self.avtolar.append(mashina)
#         self.mashina_soni +=1

#     def malumot_ber(self):
#         carr = " \n".join({avto.get_info() for avto in self.avtolar})
#         return f"{self.bozor} bozorida {self.mashina_soni} ta mashina bor. \n{carr}"

# mashina = Mashina_bozor("Ro'za_Avto")
# mashina.add_car("Gentra", 15000, 2023, "Qora")
# mashina.add_car("Malibu", 12000, 2020, "Oq")
# mashina.add_car("Nexia 3", 18000, 2021, "Kumush")
    
# print(mashina.malumot_ber())




# class Dokon :
#     def __init__ (self, mahsulot_nomi, miqdori, narxi):
#         self.mahsulot_nomi = mahsulot_nomi
#         self.miqdori = miqdori
#         self.narxi = narxi
#     def get_info(self):
#         return f"{self.mahsulot_nomi} : {self.miqdori}, {self.narxi}"
    

# class Savdo:
#     def __init__ (self, dokon):
#         self.dokon = dokon
#         self.miqdori = 0
#         self.mahsulot_nomi = []

#     def add_product(self, mahsulot_nomi, miqdori, narxi):
#         dokon = Dokon(mahsulot_nomi, miqdori, narxi)
#         self.dokon.append(dokon)

#     def malumot_ber(self):
#         product = " \n".join({prod.get_info() for prod in self.mahsulot_nomi})
#         return f"{self.dokon} do'konida {self.miqdori} ta mahsulot bor. \n{product}"

# mahsulot = Savdo("Ro'za_Dokon")
# mahsulot.add_product("Olma", 10, 14000)
# mahsulot.add_product("Banan", 5, 23000)

# print(mahsulot.malumot_ber())




# class Talaba:
#     def __init__ (self, ismi, familiyasi, yoshi, kursi):
#         self.ismi = ismi
#         self.familiyasi = familiyasi
#         self.yoshi = yoshi
#         self.kursi = kursi
#     def kursi_kotar(self):
#         self.kursi +=1
#     def graduate_uni(self):
#         bitirganmi = False
#         tugatdimi = False
#         if self.kursi == 4:
#             bitirganmi = True
#         if bitirganmi == True:
#             return "Tabriklaymiz, siz bitiruvchisiz"
#         elif self.kursi > 4:
#             tugatdimi = True
#         if tugatdimi == True:
#             return "Siz allaqachon bitiruvchisiz"
#         else:
#             return "Hali o'qishi kerak"
#     def get_student(self):
#             return f"Talaba: {self.ismi} {self.familiyasi}, uning yoshi {self.yoshi} da, {self.kursi} kursda o'qiydi "

# Talaba1 = Talaba("Roza", "Fayzullayeva",  15, 1)
# Talaba1.kursi_kotar()
# Talaba1.kursi_kotar()
# Talaba1.kursi_kotar()


# print(Talaba1.graduate_uni())

# print(Talaba1.get_student())






# class Dokon:
#     def __init__ (self, nomi, miqdori, narxi):
#         self.nomi = nomi
#         self.miqdori = miqdori
#         self.narxi = narxi
#     def narxni_ozgartir(self):
#         self.narxi += 1000
#         self.miqdori += 12
#         self.nomi = "Сыр" 
#     def narxi(self):
#         narxi_ozgardimi = True
#         if narxi_ozgardimi == True:
#             return f"Mahsulot narxi o'zgardi, yahgi narxi {self.narxi} ga teng"
#         elif narxi_ozgardimi == False:
#             return f"Mahsulot narxi ozgarmagan, narxi {self.narxi} haliyam shu"
#     def get_info(self):
#         return f"{self.nomi} , {self.miqdori} , {self.narxi}"
    
# mahsulot1 = Dokon("Sut", 15, 14000)
# mahsulot1.narxni_ozgartir()
# mahsulot1.narxni_ozgartir()

# print(mahsulot1.get_info())     








# class Talaba:
#     def __init__ (self, ism, familiya, sinf):
#         self.ism = ism
#         self.familiya = familiya
#         self.sinf = sinf
#     def get_student_info(self):
#         return f"{self.familiya} {self.ism} {self.sinf} B sinfda o'qiydi  "
        
        

# class Maktab:
#     def __init__(self, school_name, classes):
#         self.school_name = school_name
#         self.classes = classes
#         self.talaba_soni = 0
#         self.talabalar = []
#     def add_students(self, ism, familiya, sinf):
#         students = Talaba(ism, familiya, sinf)
#         self.talabalar.append(students)
#         self.talaba_soni +=1
#     def malumot_ber(self):
#         student = "\n".join([tolib.get_student_info() for tolib in self.talabalar ])
#         return f"{self.school_name} -maktabda {self.classes} - sinfda ta'lim oluvchi \n{student} "
        


# maktab_1 = Maktab("2" , 8)

# maktab_1.add_students('Roza',"Fayzullayeva", 8)
# print(maktab_1.malumot_ber())






# class Kompyuterlar :
#     def __init__(self, noutbuklar, narxlari):
#         self.noutbuklar = noutbuklar
#         self.narxlari = narxlari

#     def get_info (self):
#         return f"{self.noutbuklar} {self.narxlari}"
    

# class Dokonlar :
#     def __init__(self, dokon_nomi):
#         self.dokon_nomi = dokon_nomi
#         self.miqdori = 0
#         self.nomi = []
#     def add_comp(self, noutbuklar, narxlari):
#         kompyuter = Kompyuterlar(noutbuklar,narxlari)
#         self.nomi.append(kompyuter)
#         self.miqdori +=1     
#     def get_about(self):
#         haqida = "\n".join([pc.get_info() for pc in self.nomi])
#         return f"{self.dokon_nomi} dagi kompyuterlar soni {self.miqdori} va ular:\n {haqida}"
    

# comp1 = Dokonlar("IBM")
# comp1.add_comp ("Lenovo" , "700$")
# comp1.add_comp ("HP" , "500$")

# print(comp1.get_about())




# 15.10.2025

# class Kitob:
#     def __init__ (self, nomi, muallifi, chop_etilgan_yili):
#         self.nomi = nomi
#         self.muallifi = muallifi
#         self.chop_etilgan_yili = chop_etilgan_yili
#     def get_info(self):
#         return f"{self.nomi}, {self.muallifi}, {self.chop_etilgan_yili}"

# class Kutubxona:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.kitob_soni = 0
#         self.kitoblar = []
#     def add_book(self, nomi, muallifi, chop_etilgan_yili):
#         kitob = Kitob(nomi, muallifi, chop_etilgan_yili)
#         self.kitoblar.append(kitob)
#         self.kitob_soni +=1
#     def get_about(self):
#         about = "\n".join([book.get_info() for book in self.kitoblar])
#         return f"В библиотеке {self.nomi} есть {self.kitob_soni} книг. \n{about}"
    

# kutubxona1 = Kutubxona("G")
# kutubxona1.add_book("Капитанская дочка", "Александр Пушкин", 1836)
# kutubxona1.add_book("Война и мир", "Лев Толстой", 1869)
# kutubxona1.add_book("Мастер и Маргарита", "Михаил Булгаков", 1967)
# kutubxona1.add_book("Дон Кихот", "Мигель де Сервантес", 1605)
# kutubxona1.add_book("Убить пересмешника", "Харпер Ли", 1960)

# print(kutubxona1.get_about())










# class Book:
#     def __init__(self, book_name, book_author, book_year):
#         self.book_name = book_name
#         self.book_author = book_author
#         self.book_year = book_year
#         self.yoqimlilar = []

#     def get_info(self):
#         return f"Kitob nomi: {self.book_name}, muallifi: {self.book_author}\n Kitob chop etilgan yili: {self.book_year}"
#     def get_year(self, yil):
#         self.yil = yil
#         return f"Kitob chop etilganiga {self.yil - self.book_year} yil bo'ldi."
#     def add_favorite(self):
#         self.yoqimlilar.append(self.book_name)
#         return f"menga yoqgan kitob {self.yoqimlilar} va u haqida to'liq ma'lumot \n{self.get_info()} \n{self.get_year(2025)}"
    
# kitob1 = Book("Al-Jabr", "Al-Xorazmiy", 800)
# kitob2 = Book("Sariq devni minib", "Xudoyberdi To'xtaboyev", 1995)

# print(kitob1.get_info())
# print(kitob2.get_info())
# print(kitob1.get_year(2025))
# print(kitob2.get_year(2025))
# print(kitob1.add_favorite())
# print(kitob2.add_favorite())




