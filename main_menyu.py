class contakt:
    def __init__(self, ism, telefon, email):
        self.ism = ism
        self.telefon = telefon
        self.email = email

contakt1 = contakt('Hoshim','998999898','hoshim@22gmail.com')
data = [contakt1]

# --- Kontakt funksiyalari ---
def view_contakts(s:list):
    for i in s:
        print(f'ismi:{i.ism}\ntelefoni:{i.telefon}\nemaili:{i.email}')

import re
def add_contakt(s:list):
    print("contakt qo'shish")
    ism = input("ism kiriting>>")
    telefon = input("telefon raqam kiriting>>")
    email = input("email kiriting>>")
    s.append(contakt(ism, telefon, email))
    print("yangi contakt qo'shildi!")

def edit_contakt(s:list):
    print("ma'lumotlarni tahrirlash")
    view_contakts(s)
    yangi = input("o'zgartiriladigan contakt>>")
    for i in s:
        if i.ism == yangi:
            while True:
                print("1.ism\n2.telefon\n3.email\n4.break")
                ozgaruvchi = input("qaysi birini o'zgartirmoqchisiz>>")
                if ozgaruvchi == "1":
                    i.ism = input("yangi ism kiriting>>")
                elif ozgaruvchi == "2":
                    i.telefon = input("yangi telefon raqam>>")
                elif ozgaruvchi == "3":
                    i.email = input("yangi email>>")
                elif ozgaruvchi == "4":
                    break
                print("contakt o'zgartirildi")
            return
    else:
        print("bunday ismli contakt topilmadi!")

def del_contakt(s:list):
    print("contaktni o'chirish")
    view_contakts(s)
    ism = input("o'chiriladigan contakt ismi>>")
    for i in s:
        if i.ism == ism:
            s.remove(i)
            print("contakt o'chdi")
            return
    else:
        print("ism mavjud emas")

def contakt_meneger(s:list):
    while True:
        kod = input("1.contaktlarni ko'rish\n2.contakt qo'shish\n3.contaktlarni tahrirlash\n4.contaktni o'chirish\n5.break\n>>>")
        if kod == "1":
            view_contakts(s)
        elif kod == "2":
            add_contakt(s)
        elif kod == "3":
            edit_contakt(s)
        elif kod == "4":
            del_contakt(s)
        elif kod == "5":
            break


class sms:
    def __init__(self, kimga, matn):
        self.kimga = kimga
        self.matn = matn

sms_data = []

def send_sms(k: list, s: list):
    ism = input("kimga sms yuborasiz >>")
    matn = input("sms>>")
    for k in k:
        if k.ism == ism:
            s.append(sms(ism, matn))
            print(f"sms yuborildi!")
            return
    else:
        print("ism mavjudmas")

def view_sms(s: list):
    if not s:
        print("sms yo'q")
        return
    n = 1
    for sms in s:
        print(f"{n}. kimga: {sms.kimga}\n   sms: {sms.matn}")
        n += 1

def del_sms(s: list):
    view_sms(s)
    if not s:
        return
    x = input("qaysi smsni o'chirasiz>>")
    if x.isdigit():
        x = int(x)
        if 1 <= x <= len(s):
            s.pop(x-1)
            print("o'chirildi")

def sms_manager(k: list, s: list):
    while True:
        kod = input("1.sms yuborish\n2.smsni ko'rish\n3.sms o'chirish\n4.break\n>>>")
        if kod == "1":
            send_sms(k, s)
        elif kod == "2":
            view_sms(s)
        elif kod == "3":
            del_sms(s)
        elif kod == "4":
            break


def main_menu():
    while True:
        tanlov = input("1.contakt menejer\n2.sms menejer\n3.break\n>>>")
        if tanlov == "1":
            contakt_meneger(data)
        elif tanlov == "2":
            sms_manager(data, sms_data)
        elif tanlov == "3":
            break



main_menu()
