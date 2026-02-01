import os
os.system("cls")

#  String nomli class yarating va unga to_lower, to_upper, is_lower, 
# is_upper nomli metodlar yozing. Tayyor string metodlaridan foydalanish mumkin emas!

class String:
    def to_lower(self, matn):
        new = ''
        for i in matn:
            if ord(i) in range(65, 91):
                i = chr(ord(i) + 32) 
                new += i
            else:
                new += i
        return new
    def to_upper(self, matn):
        new = ''
        for i in matn:
            if ord(i) in range(97,123):
                i = chr(ord(i) - 32)
                new += i
            else:
                new += i
        return new        
    def is_lower(self,char):
        if ord(char) in range(97, 123):
            return True
        return False
    def is_upper(self, char):
        if ord(char) in range(65, 91):
            return True
        return False

s1 = String()
print(s1.to_lower("ZaXRo"))
print(s1.to_upper("ZaXRo"))
print(s1.is_upper('Z'))
print(s1.is_lower('z'))