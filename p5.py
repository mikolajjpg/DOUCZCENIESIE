#Zdefiniuj funkcję f(first_letter, last_letter), która dla pliku data.txt zwraca liczbę słów,
#które zaczynają się na literę first_letter i kończą na literę last_letter.
#Przykład:f("w", "d")  (tu musisz porównać wynik z innymi studentami, zależy od zawartości pliku)

def f(first_letter, last_letter):

    with open('data.txt', 'r', encoding='utf-8') as file:
        content = file.read()
        words = content.split()
        counter = 0
        for word in words:
            if word.startswith(first_letter) and word.endswith(last_letter):
                counter += 1

        return counter

if __name__=="__main__":
    print( f("w", "d"))