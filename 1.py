import os
os.system("cls")

# Talaba nomli klass e'lon qiling va unda attributlar: name, age.
# Kurs nomli klass e'lon qiling va unda attributlar: kurs_name, kurs_teacher,
# talabalar_soni=0, talabalar=[], metodlar: add(new_student), delete(new_student), info_kurs().
# Sizning vazifangiz:
# - 2 ta Kurs e'lon qilasizlar va har bitta kursga 10tadan talaba qo'shish kerak (Kursga qo'shiladigan talabalar Talaba klasidan olingan obyekt bo'ladi)
# - 2 ta talabani kursdan haydash kerak

class Talaba:
    def __init__(self, n, a):
        self.name = n
        self.age = a
    def __str__(self):
        return (f"{self.name}")
class Kurs:
    def __init__(self, k, t):
        # Talaba.__init__(self, n, a)
        self.kurs_name = k
        self.kurs_teacher = t
        self.talabalar_soni = 0
        self.talabalar = []
    def add(self, new_student):
        self.talabalar.extend(new_student)
        self.talabalar_soni = len(self.talabalar)
    def delete(self, new_student):
        if new_student in self.talabalar:
            self.talabalar.remove(new_student)
            self.talabalar_soni -= 1
        else:
            print(f"{new_student} bu kursda o'qimaydi!\n")
    def info_kurs(self):
        return f"Kurs nomi: {self.kurs_name}\nO'qituvchi: {self.kurs_teacher}\nTalabalar soni: {self.talabalar_soni}\nTalabalar: {self.talabalar}\n"
    
k1 = Kurs("Calculus", "Utkir")
talabalar = []
for i in range(1, 11):
    talaba = input(f"{i} - student ismi: ")
    age = input(f"{talaba} yoshi: ")
    student = Talaba(talaba, age)
    talabalar.append(str(student))
k1.add(talabalar)
k1.delete("Hasan")
print(k1.info_kurs())

k2 = Kurs("Physics", "Rustam")
talabalar2 = []
for i in range(1, 11):
    talaba2 = input(f"{i} - student ismi: ")
    age2 = input(f"{talaba2} yoshi: ")
    student2 = Talaba(talaba2, age2)
    talabalar2.append(str(student2))
k2.add(talabalar2)
k2.delete("Husan")
print(k2.info_kurs())

