x=8
type(8)
y=3.2
type(3.2)
z=8j+18
a="Hello World"
b= True
c= 23<22
l=[1,2,3,4]
d={"Name": "Jake",
   "Age" :27,
   "Adres": "Downtown"}
t= ( "Machine Learning", "Data Science")
type(t)
s= ( "Python", "Machine Learning", "Data Science")
type(s)
text[]
text = "The goal is to learn Python and Machine Learning"
result = text.upper().replace(",","").replace(".","").split()
text = "The goal is to turn data into information,and information in to inside."
list = ["D","A","T","A","S","C","I","E","N","C","E"]
len(list)
list[0]
list[10]
lst = ["D","A","T","A","S","C","I","E","N","C","E"]
lst[0]
lst[10]
lst[0:4]
lst.pop(8)
lst.append("Z")
lst.insert(8,"N")
my_dict = {"Christian" : ["America", 18]
        "Daisy" : ["England",12]
        "Antonio" : ["Spain",22]
        "Dante" : ["Italy",25]}
my_dict.keys()
dict = {"Christian" : ["America", 18]
        "Daisy" : ["England",12]
        "Antonio" : ["Spain",22]
        "Dante" : ["Italy",25]}
my_dict.values()
del dict
my_dict = {"christian": [ "America", 18],
            "Daisy": [ "England", 12],
           "Antonio": [ "Spain", 22],
           "Dante": [ "Italy", 25]}
my_dict.keys()
my_dict.values()
my_dict["Daisy"][1] = 13
l = [2,13,18,93,22]

def func(liste):
    even_list = []
    odd_list = []
GÖREV 4
dict = {'Christian': ["America",18],
        'Daisy':["England",12],
        'Antonio':["Spain",22],
        'Dante':["Italy",25]}
dict.keys()
dict.values()
dict["Daisy"][1] = 13
dict["Ahmet"] = ["Turkey",24]
dict.pop("Antonio")
print(dict)

GÖREV 5

l = [2,13,18,93,22]
def func (list)
    even_list = []
    odd_list = []

    for eleman in liste:
        if eleman%2==0:
            even_list.append(eleman)
        else:
            odd_list.append(eleman)

        return even_list,odd_list
even_list,odd_list = func(list)
del "l"
l =[2, 13, 18, 93, 22]

def func(lst):
    even_list = []
    odd_list = []
    for eleman in lst:
        if eleman%2==0:
            even_list.append(eleman)
        else:
            odd_list.append(eleman)
    return even_list,odd_list

even_list, odd_list = func(l)
print(even_list)
print(odd_list)

GÖREV 6

ogrenciler = ["Ali", "Veli", "Ayşe", "Talat", "Zeynep", "Ece"]

for index, ogrenci in enumerate(ogrenciler):
if index < 3:
        print(f"Mühendislik Fakültesi {index + 1} . öğrenci:{ogrenci}")
else:
        print(f"Tıp Fakültesi {index - 2} . öğrenci:{ogrenci}")

GÖREV 7

ders_kodu = ["CMP1005","PSY1001","HUK1005","SEN2204"]
kredi = [3,4,2,4]
kontenjan = [30,75,150,25]
for kd, kr, kon in zip(ders_kodu, kredi, kontenjan):
    print(f"Kredisi {kr} olan {kd} kodlu dersin kontenjanı {kon} kişidir.")

GÖREV 8

kume1 = set(["data", "python"])
kume2 = set(["data", "function", "qcut", "lambda", "python", "miuul"])
def kume_kontrol(k1, k2):
    if k1.issuperset(k2):
        return k1.intersection(k2)
    else:
        return k2.difference(k1)
sonuc = kume_kontrol(kume1, kume2)
print(sonuc)