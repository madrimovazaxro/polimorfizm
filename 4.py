import os
os.system("cls")

# Taqvim nomli class yarating va unga hijriyga (Biz foydalanadigan grigoriyan taqvimida 
# berilgan yilni hijriy yilga o'tkazadi) va grigoriyanga(hijriy yilni'
# 'grigoriyan taqvimidagi yilga o'tkazadi), is_kabisa
# (berilgan yil kabisa yili yoki emasligini tekshiradi) metodlarini yozing.

class Taqvim():
    def hijriyga(self, yil):
        return int((yil - 622)*1.03)
    def grigoryanga(self, yil):
        return int(yil//1.03 + 622) 
    def is_kabisa(self, yil):
        if yil % 100 != 0 and yil % 4 == 0 or yil % 400 == 0:
            return True
        else:
            return False 

c1 = Taqvim()
print(c1.grigoryanga(1447))
print(c1.hijriyga(2026))
print(c1.is_kabisa(1900))