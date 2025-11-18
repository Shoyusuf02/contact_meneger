class contakt:
    def __init__(self,ism,telefon,email):
        self.ism=ism
        self.telefon=telefon
        self.email=email

contakt1=contakt('Hoshim','998999898','hoshim@22gmail.com')
data=[contakt1]

def view_contakts(s:list):
    for i in s:
        print(f'ismi:{i.ism}\ntelefoni:{i.telefon}\nemaili:{i.email}')
import re
def add_contakt(s:list):
    print("contakt qo'shish")
    count=1
    while count<=3:
        ism=input("ism kiriting>>")
        a=r'^[A-Za-z]{2,}$'
        if re.match(a,ism):
            break
        else:
            print("ism noto'g'ri kiritildi")
            count+=1
    else:
        print("ism uch marta noto'g'ri kiritildi")
        return False
    x=1
    while x<=3:
        telefon=input("telefon raqam kiriting>>")
        b=r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
        if re.match(b,telefon):
            break
        else:
            print("raqam noto'g'ri")
            x+=1
    else:
        print("raqam uch marta noto'g'ri kiritildi")
        return False
    y=1
    while y<=3:
        email=input("email kiriting>>")
        c=r"[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+"
        if re.match(c,email):
            break
        else:
            print("email noto'g'ri ")
            y+=1
    else:
        print("emial uch marta noto'g'ri kiritildi")
        return False
    s.append(contakt(ism, telefon, email))
    print("yangi contakt qo'shildi!")

def edit_contakt(s:list):
    print("ma'lumotlarni tahrirlash")
    view_contakts(s)
    yangi=input("o'zgartiriladigan contakt>>")
    for i in s:
        if i.ism==yangi:
            while True:
                print("1.ism\n2.telefon\n3.email\n4.break")
                ozgaruvchi=input("qaysi birini o'zgartirmoqchisiz>>")
                if ozgaruvchi=="1":
                    yangi_ism=input("yangi ism kiriting>>")
                    i.ism=yangi_ism
                elif ozgaruvchi=="2":
                    yangi_tel=input("yangi telefon raqam>>")
                    i.telefon=yangi_tel
                elif ozgaruvchi=="3":
                    yangi_email=input("yangi email>>")
                    i.email=yangi_email
                elif ozgaruvchi=="4":
                    print("tahrirlash tohtatildi")
                    break
                else:
                    print("quyidagilardan tanlang 1,2,3,4")
                print("contakt o'zgartirildi")
            return
    else:
        print("bunday ismli contakt topilmadi!")

def del_contakt(s:list):
    print("contaktni o'chirish")
    view_contakts(s)
    ism=input("o'chiriladigan contakt ismi>>")
    for i in s:
        if i.ism==ism:
            s.remove(i)
            print("contakt o'chdi")
            return
    else:
        print("ism mavjud emas")

def contakt_meneger(s:list):
    while True:
        kod=input("1.contaktlarni ko'rish\n2.contakt qo'shish\n3.contaktlarni tahrirlash\n4.contaktni o'chirish\n5.break\n>>>")
        if kod=="1":
            view_contakts(s)
        elif kod=="2":
            add_contakt(s)
        elif kod=="3":
            edit_contakt(s)
        elif kod=="4":
            del_contakt(s)
        else:
            break


contakt_meneger(data)
