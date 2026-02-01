import os
os.system("cls")

# Harflar(ruscha, inglizcha) bilan ishlash uchun Convertor nomli class yarating. 
# Bu classga ru_to_en (ruscha matnni inglizcha holatini qaytaradi) va
# en_to_ru (inglizcha matnni ruscha holatini qaytaradi) nomli metodlar yozing.
# Masalan, en_to_ru metodiga "Salom dunyo" kiritilsa "Ð¡Ð°Ð»Ð¾Ð¼ Ð´ÑƒÐ½Ñ‘" 
# holatga o'tkazsin. Ð, Ñ, ÑŽ kabi harflarga etibor bering.

from translate import Translator
class Convertor:
    def ru_to_en(self, matn):
        translator = Translator(to_lang='en', from_lang='ru')
        translation = translator.translate(matn)
        return translation
    def en_to_ru(self, matn):
        translator = Translator(to_lang='ru', from_lang='en')
        translation = translator.translate(matn)
        return translation

c1 = Convertor()
print(c1.en_to_ru("Hello World"))
print(c1.ru_to_en("Привет Мир"))